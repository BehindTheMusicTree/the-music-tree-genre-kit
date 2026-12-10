"""Validate semantic relations before deriving presentation, membership or provenance."""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Iterable, Mapping
from copy import deepcopy
from functools import cache
from importlib.resources import files
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import ValidationError

from .validation import GraphValidationError, topological_order


@cache
def _schema_validator() -> Draft202012Validator:
    return Draft202012Validator(load_genre_graph_schema(), format_checker=FormatChecker())


def load_genre_graph_schema() -> dict:
    resource = files("the_music_tree_genre_graph") / "genre_graph.schema.json"
    return json.loads(resource.read_text(encoding="utf-8"))


def umbrella_overviews(payload: Mapping[str, Any]) -> frozenset[str]:
    """Overview ids with at least one member: any classification child, genre or overview."""
    overviews = {node["id"] for node in payload["nodes"] if node["isOverview"]}
    return frozenset(
        relation["parentId"]
        for relation in payload["relations"]
        if relation["type"] == "classification" and relation["parentId"] in overviews
    )


def with_derived_umbrellas(payload: Mapping[str, Any]) -> dict[str, Any]:
    """A deep copy whose overview nodes carry ``isUmbrella`` from ``umbrella_overviews``; genre nodes untouched."""
    derived: dict[str, Any] = deepcopy(dict(payload))
    umbrellas = umbrella_overviews(derived)
    for node in derived["nodes"]:
        if node["isOverview"]:
            node["isUmbrella"] = node["id"] in umbrellas
    return derived


RELATION_TYPES = ("classification", "derivation", "influence", "succession")
QUERY_RELATIONS = (
    "classification",
    "lineage",
    "membership",
    "derivation",
    "influence",
    "succession",
    "restricted",
)
SELECTION_SCOPES = ("restricted", "extended", "expressions")


class GenreGraph:
    """An immutable validated snapshot. All edges point from child to parent.

    ``classification`` relations split by target into two views: ``lineage`` (genre under genre)
    and ``membership`` (genre or overview under overview); ``classification`` is their union. Each
    non-overview genre has regions (``regions``): its own overviews by membership or, when it has none,
    those inherited from its regional lineage parents. A genre with regions is regional; without, it is
    global and must descend from a listed global root. An overview is always regional and is its own region. A lineage edge is computed as restricted
    (the child stays inside the parent's region) or an expression (the child leaves it, or a
    regional genre sits under a global one). ``derivation`` and ``influence`` are descriptive only.

    ``succession`` (predecessor overview to successor overview) is not containment: boundary and umbrella checks
    ignore it, while access, selection and region reduction climb it like a membership.
    """

    def __init__(self, payload: dict[str, Any]):
        try:
            _schema_validator().validate(payload)
        except ValidationError as error:
            path = ".".join(str(part) for part in error.absolute_path)
            raise GraphValidationError(f"Invalid graph contract at {path or '<root>'}: {error.message}") from error
        self._payload = deepcopy(payload)
        self._nodes: dict[str, dict] = {}
        for node in self._payload["nodes"]:
            if node["id"] in self._nodes:
                raise GraphValidationError(f"Duplicate node identity: {node['id']}")
            self._nodes[node["id"]] = node
        self._relations: dict[str, dict[str, set[str]]] = {
            view: {node: set() for node in self._nodes} for view in QUERY_RELATIONS if view != "restricted"
        }
        self._index_relations()
        self.classification_order = topological_order(self._relations["lineage"], "classification")
        self.regional_order = topological_order(self._relations["membership"], "regional membership")
        self._index_overview_ancestors()
        derivation = self._relations["derivation"]
        influence = self._relations["influence"]
        topological_order(derivation, "derivation")
        topological_order(influence, "influence")
        for child, parents in influence.items():
            for parent in sorted(parents & derivation[child]):
                raise GraphValidationError(
                    f"Influence is already implied by derivation: {child} -> {parent}",
                    paths=[(child, parent)],
                )
        self._index_regional_ancestors()
        self._index_roots()
        self._index_regions()
        self._validate_display_parents()
        self._children: dict[str, dict[str, frozenset[str]]] = {}
        for kind, parents in self._relations.items():
            children: dict[str, set[str]] = {node: set() for node in self._nodes}
            for child, ancestors in parents.items():
                for parent in ancestors:
                    children[parent].add(child)
            self._children[kind] = {node: frozenset(values) for node, values in children.items()}
        self._validate_umbrellas()
        self._index_restricted()
        self._index_access()

    @property
    def node_ids(self) -> frozenset[str]:
        return frozenset(self._nodes)

    def node(self, node_id: str) -> dict:
        return deepcopy(self._nodes[node_id])

    def to_payload(self) -> dict:
        return deepcopy(self._payload)

    def parents(self, node_id: str, relation: str) -> frozenset[str]:
        return frozenset(self._relations[relation][node_id])

    def children(self, node_id: str, relation: str) -> frozenset[str]:
        return self._children[relation][node_id]

    def _index_relations(self) -> None:
        for relation in self._payload["relations"]:
            child, parent, kind = relation["childId"], relation["parentId"], relation["type"]
            if child not in self._nodes or parent not in self._nodes:
                raise GraphValidationError(f"Missing {kind} reference: {child} -> {parent}")
            child_ov, parent_ov = self._is_overview(child), self._is_overview(parent)
            if kind == "classification":
                if parent_ov:
                    views = ("membership",)
                elif not child_ov:
                    views = ("lineage",)
                else:
                    raise GraphValidationError(
                        f"Invalid classification scope: an overview cannot be classified under a non-overview genre: "
                        f"{child} -> {parent}"
                    )
            elif kind == "succession":
                if child == parent or not (child_ov and parent_ov):
                    raise GraphValidationError(f"Invalid {kind} scope: {child} -> {parent}")
                views = ()
            elif child != parent and not child_ov and not parent_ov:
                views = ()
            else:
                raise GraphValidationError(f"Invalid {kind} scope: {child} -> {parent}")
            if parent in self._relations[kind][child]:
                raise GraphValidationError(f"Duplicate {kind} relation: {child} -> {parent}")
            for view in (kind, *views):
                self._relations[view][child].add(parent)
        for child, parents in self._relations["succession"].items():
            for parent in sorted(parents & self._relations["classification"][child]):
                raise GraphValidationError(
                    f"Succession duplicates a classification: {child} -> {parent}", paths=[(child, parent)]
                )

    def _is_overview(self, node_id: str) -> bool:
        return self._nodes[node_id]["isOverview"]

    def state(self, node_id: str) -> str:
        """``global`` or ``regional``; an overview is always ``regional``."""
        if self._is_overview(node_id):
            return "regional"
        return self._state[node_id]

    def regions(self, node_id: str) -> frozenset[str]:
        """The overviews a genre belongs to: its own, or those inherited from its regional parents.

        An overview is its own region.
        """
        if self._is_overview(node_id):
            return frozenset({node_id})
        return self._regions[node_id]

    def edge_kind(self, child: str, parent: str) -> str:
        """``restricted`` or ``expression`` for a lineage edge."""
        try:
            return self._edge_kind[(child, parent)]
        except KeyError:
            raise GraphValidationError(f"Not a lineage relation: {child} -> {parent}") from None

    def expression_parents(self, node_id: str) -> frozenset[str]:
        """Lineage parents this node is a regional expression of."""
        return frozenset(
            parent
            for parent in self._relations["lineage"][node_id]
            if self._edge_kind[(node_id, parent)] == "expression"
        )

    def _index_regional_ancestors(self) -> None:
        regional = self._relations["membership"]
        found: dict[str, frozenset[str]] = {}
        for node in self.regional_order:
            above: set[str] = set()
            for parent in regional[node]:
                above.add(parent)
                above.update(found[parent])
            found[node] = frozenset(above)
        self._regional_ancestors = found

    def _index_overview_ancestors(self) -> None:
        """Overviews above each overview by membership or succession, which must stay acyclic together."""
        membership, succession = self._relations["membership"], self._relations["succession"]
        parents = {node: membership[node] | succession[node] for node in self._nodes}
        order = topological_order(parents, "regional ancestry")
        found: dict[str, frozenset[str]] = {}
        for node in order:
            above: set[str] = set()
            for parent in parents[node]:
                above.add(parent)
                above.update(found[parent])
            found[node] = frozenset(above)
        self._overview_ancestors = found

    def _inside(self, region: str, other: str) -> bool:
        """``region`` is ``other`` or lies below it by regional membership."""
        return region == other or other in self._regional_ancestors[region]

    def _most_specific(self, regions: set[str]) -> frozenset[str]:
        return frozenset(
            region
            for region in regions
            if not any(other != region and region in self._overview_ancestors[other] for other in regions)
        )

    def _index_roots(self) -> None:
        roots: set[str] = set()
        for root in self._payload["globalRoots"]:
            node = root["nodeId"]
            if node not in self._nodes:
                raise GraphValidationError(f"Unknown global root: {node}")
            if node in roots:
                raise GraphValidationError(f"Duplicate global root: {node}")
            if self._is_overview(node):
                raise GraphValidationError(f"Global root is an overview: {node}")
            if self._relations["lineage"][node]:
                raise GraphValidationError(f"Global root has a classification parent: {node}")
            if self._relations["membership"][node]:
                raise GraphValidationError(f"Global root cannot be a regional member: {node}")
            roots.add(node)
        self._roots = frozenset(roots)

    def _index_regions(self) -> None:
        """Regions, state and edge kinds, computed parents first."""
        lineage = self._relations["lineage"]
        regional = self._relations["membership"]
        regions: dict[str, frozenset[str]] = {}
        state: dict[str, str] = {}
        edge_kind: dict[tuple[str, str], str] = {}
        for node in self.classification_order:
            if self._is_overview(node):
                continue
            parents = sorted(lineage[node])
            own = regional[node]
            if own:
                found = frozenset(own)
            else:
                found = self._most_specific({region for parent in parents for region in regions[parent]})
            regions[node] = found
            if found:
                state[node] = "regional"
            elif node in self._roots or (parents and all(state[parent] == "global" for parent in parents)):
                state[node] = "global"
            else:
                raise GraphValidationError(f"Genre without region or global root: {node}", paths=[(node,)])
            for parent in parents:
                kind = self._boundary(node, parent, own_regions=bool(own), regions=regions, state=state)
                edge_kind[(node, parent)] = kind
        self._regions, self._state, self._edge_kind = regions, state, edge_kind

    def _boundary(self, node, parent, *, own_regions, regions, state) -> str:
        if state[node] == "global":
            return "restricted"
        if state[parent] == "global":
            return "expression"
        if not own_regions:
            return "restricted"
        child_regions, parent_regions = regions[node], regions[parent]
        if all(any(self._inside(region, other) for other in parent_regions) for region in child_regions):
            return "restricted"
        if all(
            any(region != other and self._inside(other, region) for other in parent_regions) for region in child_regions
        ):
            raise GraphValidationError(
                f"Genre is broader than its classification parent: {node} -> {parent}", paths=[(node, parent)]
            )
        return "expression"

    def _validate_display_parents(self) -> None:
        for node, data in self._nodes.items():
            if parent := data.get("displayParentId"):
                transmitting = self._relations["classification"][node] | self._relations["succession"][node]
                if parent not in transmitting:
                    raise GraphValidationError(f"Display parent is not an accepted parent: {node} -> {parent}")

    def _validate_umbrellas(self) -> None:
        """An overview's flag is derived; a genre's is curated but needs a classification child."""
        umbrellas = umbrella_overviews(self._payload)
        for node, data in self._nodes.items():
            if data["isOverview"]:
                expected = node in umbrellas
                if data["isUmbrella"] != expected:
                    raise GraphValidationError(f"Contradictory isUmbrella on {node}: expected {expected}")
            elif data.get("isUmbrella", False) and not self.children(node, "classification"):
                raise GraphValidationError(
                    f"Umbrella genre without classification child: {node}; "
                    "remove it from the umbrella list or give it a child",
                    paths=[(node,)],
                )

    def ancestors(self, node_id: str, relation: str) -> frozenset[str]:
        found: set[str] = set()
        pending = [node_id]
        while pending:
            for parent in self._relations[relation][pending.pop()]:
                if parent not in found:
                    found.add(parent)
                    pending.append(parent)
        return frozenset(found)

    def descendants(self, node_id: str, relation: str) -> frozenset[str]:
        found: set[str] = set()
        pending = [node_id]
        while pending:
            for child in self.children(pending.pop(), relation):
                if child not in found:
                    found.add(child)
                    pending.append(child)
        return frozenset(found)

    def _index_restricted(self) -> None:
        """Population and regions only climb membership and restricted lineage edges."""
        restricted = {
            node: set(parents) | self._relations["succession"][node]
            for node, parents in self._relations["membership"].items()
        }
        for (child, parent), kind in self._edge_kind.items():
            if kind == "restricted":
                restricted[child].add(parent)
        topological_order(restricted, "restricted")
        self._relations["restricted"] = restricted
        children: dict[str, set[str]] = {node: set() for node in self._nodes}
        for child, parents in restricted.items():
            for parent in parents:
                children[parent].add(child)
        self._children["restricted"] = {node: frozenset(values) for node, values in children.items()}

    def _index_access(self) -> None:
        """Access climbs every lineage edge, then the regions of the node and their ancestors.

        An expression therefore reaches the lineage of its parent but never the parent's regions.
        Ancestors are computed once, parents first.
        """
        parents_by_node = self._relations["lineage"]
        lineage: dict[str, frozenset[str]] = {}
        for node in self.classification_order:
            found: set[str] = set()
            for parent in parents_by_node[node]:
                found.add(parent)
                found.update(lineage[parent])
            lineage[node] = frozenset(found)
        access: dict[str, frozenset[str]] = {}
        for node in self._nodes:
            found = set(lineage[node])
            if not self._is_overview(node):
                for region in self._regions[node]:
                    found.add(region)
                    found.update(self._overview_ancestors[region])
            else:
                found.update(self._overview_ancestors[node])
            access[node] = frozenset(found)
        self._access_ancestors = access
        descendants: dict[str, set[str]] = {node: set() for node in self._nodes}
        for node, ancestors in access.items():
            for ancestor in ancestors:
                descendants[ancestor].add(node)
        self._access_descendants = {node: frozenset(values) for node, values in descendants.items()}

    def selected_nodes(
        self, node_id: str, *, scope: str = "extended", include_descendants: bool = True
    ) -> frozenset[str]:
        """Select a node and everything that reaches it by access.

        ``restricted`` covers the node and its descendants by membership and restricted
        lineage edges that also reach the node by access; ``extended`` every descendant by access; ``expressions`` what
        ``extended`` adds to ``restricted``, without the node itself (so empty without descendants).
        """
        if scope not in SELECTION_SCOPES or node_id not in self._nodes:
            raise GraphValidationError(f"Invalid selection scope {scope} for {node_id}")
        if not include_descendants:
            return frozenset() if scope == "expressions" else frozenset({node_id})
        extended = self._access_descendants[node_id] | {node_id}
        if scope == "extended":
            return extended
        restricted = (self.descendants(node_id, "restricted") | {node_id}) & extended
        return restricted if scope == "restricted" else extended - restricted

    def normalize_attributions(self, node_ids: Iterable[str]) -> frozenset[str]:
        """Remove ancestors only when inclusive selection preserves their access."""
        direct = frozenset(node_ids)
        unknown = direct - self.node_ids
        if unknown:
            raise GraphValidationError(f"Unknown attribution nodes: {sorted(unknown)}")
        # Access is not transitive (an expression reaches its parent's lineage but not its regions), so a node is
        # dropped only when the survivors still cover it and everything above it.
        # Dropping the topmost nodes first keeps the result independent of input order.
        covers = {node: self._access_ancestors[node] | {node} for node in direct}
        counts = Counter(member for cover in covers.values() for member in cover)
        kept = set(direct)
        for node in sorted(direct, key=lambda item: (len(self._access_ancestors[item]), item)):
            if all(counts[member] > 1 for member in covers[node]):
                kept.discard(node)
                counts.subtract(covers[node])
        return frozenset(kept)

    def refinement_nodes(self, node_ids: Iterable[str]) -> frozenset[str]:
        return frozenset(
            node for node in self.normalize_attributions(node_ids) if self._nodes[node].get("isUmbrella", False)
        )

    def reduced_regional_relations(self) -> frozenset[tuple[str, str]]:
        """Return the unique DAG reduction of accepted membership.

        A genre's membership is redundant through the membership or succession of another of its overviews; an
        overview's only through membership, since dropping it would remove a containment.
        """
        result = set()
        for child, parents in self._relations["membership"].items():
            redundant = set()
            for parent in parents:
                if self._is_overview(child):
                    redundant.update(self.ancestors(parent, "membership"))
                else:
                    redundant.update(self._overview_ancestors[parent])
            result.update((child, parent) for parent in parents - redundant)
        return frozenset(result)

    def merged(self, source: str, target: str, provenance: Mapping[str, str]) -> GenreGraph:
        """Return the graph where ``source`` is absorbed by ``target``.

        Idempotent: once ``source`` is gone the graph is returned unchanged. Relations and
        display parents of ``source`` move to ``target``. A merge may not change the global
        state of any other node; a root merged into its descendant passes its rootship on.
        """
        if target not in self._nodes:
            raise GraphValidationError(f"Unknown merge target: {target}")
        if source not in self._nodes:
            return self
        if source == target:
            raise GraphValidationError(f"Cannot merge a node into itself: {source}")
        if self._is_overview(source) != self._is_overview(target):
            raise GraphValidationError(f"Cannot merge an overview and a non-overview: {source} -> {target}")
        payload = self.to_payload()

        def remap(node: str) -> str:
            return target if node == source else node

        def key(relation: dict) -> tuple[str, str, str]:
            return relation["childId"], relation["parentId"], relation["type"]

        untouched = {key(r) for r in payload["relations"] if source not in (r["childId"], r["parentId"])}
        relations: list[dict] = []
        seen = set(untouched)
        for relation in payload["relations"]:
            if source in (relation["childId"], relation["parentId"]):
                relation = {**relation, "childId": remap(relation["childId"]), "parentId": remap(relation["parentId"])}
                if relation["childId"] == relation["parentId"] or key(relation) in seen:
                    continue
                seen.add(key(relation))
            relations.append(relation)
        # A pair that is both a classification and a succession keeps the classification.
        classified = {(r["childId"], r["parentId"]) for r in relations if r["type"] == "classification"}
        relations = [
            r for r in relations if r["type"] != "succession" or (r["childId"], r["parentId"]) not in classified
        ]
        source_display = self._nodes[source].get("displayParentId")
        nodes = []
        for node in payload["nodes"]:
            if node["id"] == source:
                continue
            if node.get("displayParentId") == source:
                if node["id"] == target and source_display and source_display != target:
                    node["displayParentId"] = source_display
                elif node["id"] == target:
                    del node["displayParentId"]
                else:
                    node["displayParentId"] = target
            nodes.append(node)
        roots = [root for root in payload["globalRoots"] if root["nodeId"] != source]
        if source in self._roots:
            if all(root["nodeId"] != target for root in roots):
                roots.append({"nodeId": target, "provenance": dict(provenance)})
        merged = GenreGraph(
            with_derived_umbrellas({**payload, "nodes": nodes, "relations": relations, "globalRoots": roots})
        )
        changed = sorted(node for node in merged.node_ids if node != source and merged.state(node) != self.state(node))
        if changed:
            raise GraphValidationError(
                f"Merging {source} into {target} changes the state of: {changed}", paths=[tuple(changed)]
            )
        return merged

    def ancestry_subgraph(self, node_id: str) -> dict:
        """Share ancestor nodes instead of enumerating every regional path."""
        reachable = self.ancestors(node_id, "restricted") | {node_id}
        return {
            "nodes": [self.node(node) for node in sorted(reachable)],
            "relations": [
                deepcopy(edge)
                for edge in self._payload["relations"]
                if edge["type"] in ("classification", "succession")
                and edge["childId"] in reachable
                and edge["parentId"] in self._relations["restricted"][edge["childId"]]
            ],
        }
