# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

This file is maintained by release-please from Conventional-Commit PR titles; do not edit it by hand.
Entries before the release-please adoption were written manually. Changes that require a consumer
(`hear-the-music-tree-api`, `grow-the-music-tree-api`) to update its own code are marked as breaking
(`feat!:` / `BREAKING CHANGE:`).

## [0.82.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.81.0...v0.82.0) (2026-12-10)


### ⚠ BREAKING CHANGES

* **genre-graph:** derive overview umbrella from members only ([#396](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/396))

### Features

* **genre-graph:** derive overview umbrella from members only ([#396](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/396)) ([99bd2f0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/99bd2f083457f915c616e2f24f432ed91b543484))

## [0.81.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.80.0...v0.81.0) (2026-12-10)


### Features

* **playlist:** order genre playlist tracks by track id ([#394](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/394)) ([cfa14bf](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/cfa14bfa1f00f1d1eef134e9b5233f1df3234509))

## [0.80.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.79.0...v0.80.0) (2026-12-07)


### ⚠ BREAKING CHANGES

* **criteria:** the criteria lineage, ascendants, additional_primary_parents and secondary_parents are removed; tree import rejects primary_parents/secondary_parents.

### Features

* **criteria:** remove the criteria lineage and multi-parent links ([#387](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/387)) ([cbcff05](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/cbcff053866fe209bcb3d1ff14c3834cd042cef9))

## [0.79.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.78.0...v0.79.0) (2026-12-07)


### ⚠ BREAKING CHANGES

* **genre-graph:** store graph metadata in columns, keep the payload in revisions ([#385](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/385))

### Features

* **genre-graph:** store graph metadata in columns, keep the payload in revisions ([#385](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/385)) ([55abcbe](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/55abcbe89062045023da5286eb8125321e587d4d))

## [0.78.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.77.1...v0.78.0) (2026-12-06)


### ⚠ BREAKING CHANGES

* **db:** require PostgreSQL and drop SQLite support ([#383](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/383))

### Features

* **db:** require PostgreSQL and drop SQLite support ([#383](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/383)) ([6abd181](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/6abd181b85e48cfa62272ebcc7309b1f3731fd45))

## [0.77.1](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.77.0...v0.77.1) (2026-12-06)


### Performance Improvements

* **graph:** cover attribution lookups by node with an index-only scan ([#380](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/380)) ([946340f](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/946340fa6286cf1313fbdc006d4df378d4ad4da7))

## [0.77.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.76.0...v0.77.0) (2026-12-06)


### ⚠ BREAKING CHANGES

* **genre-graph:** contract 7, succession relation between overviews ([#378](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/378))

### Features

* **genre-graph:** contract 7, succession relation between overviews ([#378](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/378)) ([e18b40d](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/e18b40d81d53ca3efd5192589b76fd12ed41fe72))

## [0.76.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.75.0...v0.76.0) (2026-12-05)


### Features

* **genre-graph:** expose the selected attributions query ([#375](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/375)) ([ffbfd49](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/ffbfd491f17af995c5cdf1888fb3f9685fabd182))

## [0.75.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.74.3...v0.75.0) (2026-12-03)


### Features

* **genre-graph:** allow curated umbrellas on non-overview genres ([#370](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/370)) ([fa6caee](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/fa6caee753f27c2cc7a3dc00b69a378d5c8b6a81))

## [0.74.3](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.74.2...v0.74.3) (2026-12-02)


### Documentation

* **readme:** point the test badge at validate.yml ([#367](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/367)) ([82ef328](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/82ef3288fde30caca50fd9c11bf37dad3d402e8d))

## [0.74.2](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.74.1...v0.74.2) (2026-12-01)


### Bug Fixes

* **serializer:** allow null parent and type side as CriteriaSide ([#365](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/365)) ([1b9d485](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/1b9d4854c73129f9021b9810fb4908657616d5dd))

## [0.74.1](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.74.0...v0.74.1) (2026-12-01)


### Bug Fixes

* **deps:** require graph 0.8.0 ([#360](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/360)) ([0ecb1c6](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/0ecb1c60481737f6bbac35daf6d0d22a9e938389))

## [0.74.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.73.2...v0.74.0) (2026-12-01)


### ⚠ BREAKING CHANGES

* **genre-graph:** contract 6, isOverview replaces kind ([#356](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/356))

### Features

* **genre-graph:** contract 6, isOverview replaces kind ([#356](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/356)) ([e5f626e](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/e5f626e8edfa079a89bd1449389c4a117c4ecab0))

## [0.73.2](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.73.1...v0.73.2) (2026-11-27)


### Performance Improvements

* **genre-graph:** keep first-load publication writes off their targets ([#353](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/353)) ([582f5c3](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/582f5c30977de434b5b2c0658ac184c60833cdd0))

## [0.73.1](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.73.0...v0.73.1) (2026-11-26)


### Bug Fixes

* **deps:** require graph 0.7.0 ([#350](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/350)) ([3061cb7](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/3061cb74b6973aa8e13bdbc60e5edd44e9737060))

## [0.73.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.72.6...v0.73.0) (2026-11-26)


### ⚠ BREAKING CHANGES

* **genre-graph:** contract 5 with global roots and three relations ([#348](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/348))

### Features

* **genre-graph:** contract 5 with global roots and three relations ([#348](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/348)) ([3721139](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/37211390ff3483b87809dd6d3e20680def471700))

## [0.72.6](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.72.5...v0.72.6) (2026-11-25)


### Bug Fixes

* **deps:** bump api-kit to v0.12.5 ([#344](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/344)) ([61d7fbd](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/61d7fbdc72b6b1ec0de5c32f374c0ff7399c2783))

## [0.72.5](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.72.4...v0.72.5) (2026-11-25)


### Bug Fixes

* **deps:** bump api-kit to v0.12.4 for page_size validation ([#341](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/341)) ([d486785](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/d4867859b22ced4a7fef4d8621f6315553e87f8f))

## [0.72.4](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.72.3...v0.72.4) (2026-11-24)


### Performance Improvements

* **genre-graph:** keep the first publication's affected set on semi-joins ([#336](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/336)) ([70585de](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/70585de0d55a2e255e1685e3fc81bea4e4dd237d))

## [0.72.3](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.72.2...v0.72.3) (2026-11-24)


### Performance Improvements

* **genre-graph:** publish first assignments without per-row overhead ([#333](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/333)) ([ac99fad](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/ac99fadcc21fe0b5daab708b801f19359ae62300))

## [0.72.2](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.72.1...v0.72.2) (2026-11-22)


### Bug Fixes

* **deps:** require graph 0.6.1 for restricted access ([#331](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/331)) ([dd3ee4f](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/dd3ee4fdf83cf0787b49916a42cdce1404b59f7d))

## [0.72.1](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.72.0...v0.72.1) (2026-11-22)


### Bug Fixes

* **graph:** respect regional access in restricted scope ([#329](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/329)) ([52fa2d0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/52fa2d06d37954de58e984c5af60e85eef6a90eb))

## [0.72.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.71.0...v0.72.0) (2026-11-21)


### ⚠ BREAKING CHANGES

* **genre-graph:** allow classification and derivation to coexist ([#327](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/327))

### Bug Fixes

* **genre-graph:** allow classification and derivation to coexist ([#327](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/327)) ([19f2f0a](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/19f2f0a068be609167ceda43aba0337cd5ec966a))

## [0.71.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.70.0...v0.71.0) (2026-11-21)


### ⚠ BREAKING CHANGES

* **genre-graph:** contract 4 with computed restricted/expression classification edges ([#324](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/324))

### Features

* **genre-graph:** contract 4 with computed restricted/expression classification edges ([#324](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/324)) ([4710201](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/4710201b52ed73a2cd1a5d18990eb9bfe2a024c0))

## [0.70.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/v0.69.0...v0.70.0) (2026-11-21)


### Features

* **genre-graph:** add derivation relation and contract 3 ([#319](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/319)) ([cfc8f97](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/cfc8f97110d5e8f600632f36d37df2d7fc2fe3ea))


### Bug Fixes

* **deps:** allow graph 0.4 in the kit dependency range ([#321](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/321)) ([17c8980](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/17c89804e2d872d26845b5936b4428a284974c5b))

## [0.69.0] - 2026-11-20

### Breaking

- **Genre graph contract**: `boundaries`, `canonicalState` and `isUnacceptedRoot` are removed; `canonicalRoots` is required (an empty list is valid). A genre is canonical when it is, or descends by classification from, a listed root; otherwise it is regional and must reach an overview. Regional genres reaching no overview, mixed canonical/regional classification parents and invalid roots are rejected.
- **Selection scopes**: access is typed (one expression-to-style jump, then classification only). `canonical` selects the genre and its classification descendants; `regional` adds the expressions and regional population reaching it. `normalize_attributions` keeps `{USA, French country}` and no longer drops a node whose region the survivors do not cover.
- **Stored graphs**: persisted datasets and archived revisions in the old format (`boundaries`, `canonicalState`) fail the new schema; re-import them. Such revisions can no longer be restored. A regional style's expression that shares every region with it is now rejected. `merge_graph_nodes` is idempotent only when retried with the current revision.
- `canonical_state` stored on graph nodes now comes from `GenreGraph.canonical_state`; the `before_entry` and `after_exit` states and `boundary_results` are gone.

### Added

- `GenreGraph.merged(source, target, provenance)` (idempotent, same kind, relations and display parents moved, rootship passed on) and `merge_graph_nodes(key=, source=, target=, provenance=, expected_revision=)`, which publishes the merge as one revision and retires the source so attributions follow. Tests cover the contract, storage, revision conflicts and restoration.

### Changed

- **Docs**: `docs/genre-graph-v2.md` and `docs/genre-graph-fixture-matrix.md` are now in English; contract wording, identifiers and witness IDs are unchanged.
- **`the-music-tree-genre-graph` 0.3.0** (workspace bound `>=0.3.0,<0.4.0`).

## [0.68.0] - 2026-11-20

### Added

- **Genre graph**: expressions of non-canonical styles (`before_entry`/`after_exit`) are valid and selected with their style, canonical `regional`/`all` scopes and region. Documented in `docs/genre-graph-v2.md` and the fixture matrix (E11–E13); tests cover each path.
- **`docs/genre-graph-fixture-matrix.md`**: matrice synthétique des 64 témoins B/M/R/E du graphe v2, liée depuis `docs/genre-graph-v2.md` §Fixtures et validation, pour que les consommateurs référencent les mêmes IDs.

### Changed

- **`the-music-tree-genre-graph` 0.2.0** (workspace bound `>=0.2.0,<0.3.0`).

### Breaking

- Genre graph validation now rejects a classified genre as a regional member (only classification roots may be regional); migrate such genres to expressions. The "expression style must be canonical" rule is removed.

## [0.67.0] - 2026-11-19

### Improved

- **`graph_read_transaction` skips the graph payload by default**: it defers `GenreGraphDataset.payload` (the whole serialized graph, ~1,710 nodes decoded on every call) and takes `with_payload=True` for the callers that return it. Readers that only need `revision` / `membership_revision` no longer pay the JSON decode (grow's artist-songs list regressed from ~48 ms to ~118 ms p50 because of it). Tested without the `payload` column in the SQL, with `with_payload=True`, and with a deferred read staying on the snapshot during a concurrent import.

### Breaking

- `graph_read_transaction(key=...)` now defers `payload`. A `payload` read after the block exits issues a separate query outside the snapshot; consumers that do so must pass `with_payload=True` (grow's `ReferenceGraphView.get` reads it inside the block).

## [0.66.0] - 2026-11-19

### CI

- **Full test suite on PostgreSQL**: the `Pytest PostgreSQL (psycopg3|psycopg2)` jobs replace `Graph PostgreSQL transactions (…)` and run every test under `tests.postgres_settings` (the same `fixture_app` as SQLite) instead of two hand-picked files, so vendor-specific paths and raw SQL are covered by default. The `graph_storage_app` stub is removed, and fixture migrations `0003` (SQLite-only table rebuild) and `0012`/`0015` (a genre constraint on an inherited parent column) no longer break on PostgreSQL. Coverage stays enforced by the SQLite `Pytest` job.

### Breaking

- **`select_tracks` takes a node**: `select_tracks(tracks, *, node, scope=GraphScope.ALL, include_descendants=True)` replaces the `key`/`identity` signature, so callers that already hold the `GenreGraphNode` no longer pay for the dataset and node reads, and the call itself issues no query. An inactive node selects nothing instead of raising, and a missing dataset no longer raises `DoesNotExist`. An unknown scope, or a non-canonical node with a scope other than `all`, raises `GraphValidationError`. The node must be read in the same snapshot that evaluates the result. New `GraphScope` enum (`all`, `canonical`, `regional`) also backs the `graph_access_scope` constraint. Tests cover inactive nodes, invalid scopes, enum/string scopes, direct-only selection and the query count.

### Documentation

- `GenreGraphAttributionRevision` documents that attribution history is an append-only audit that outlives its track: `track_id` is deliberately not a foreign key, and pruning history is a retention decision rather than a cascade.

## [0.65.0] - 2026-11-18

### Breaking

- **One node per track and dataset**: `GenreGraphAttribution` gains an immutable `dataset` (denormalized from its node, composite FK on PostgreSQL and triggers on SQLite) with `UNIQUE(dataset, track)` kit-wide, replacing `UNIQUE(track, node)`. `replace_track_attributions` and `restore_track_attributions` reject more than one identity, `publish_staged_attributions` rejects staged sets with several nodes per track, and `effective_attributions` now returns the dataset's active attributions without the "more precise" normalization (`tracks_needing_refinement` keeps umbrella semantics). Direct SQL inserts into the attribution table must write `dataset_id`. Migration `0022` backfills `dataset` and fails, naming the dataset and the track, while a track holds several nodes in one dataset; it never picks a node. Tests cover the API, staged publication, direct-SQL and migration rejection, and dataset immutability.

### Removed

- Drop the tracked `.agent-plans/.gitignore`: plans now live in the common git directory.

## [0.64.0] - 2026-11-18

### Added

- Optional `overview_type` (`current` | `historical`, wire name `overviewType`) on a genre tree-import node, accepted and validated but not persisted yet. A `current` overview is always an umbrella, so it may have no child.

### Changed

- Umbrella validation now runs on the whole imported tree instead of per node: an umbrella is valid when it is a `current` overview, has a nested child, or is referenced by another node's `primary_parents`. An umbrella without `overview_type` (canonical tree) still needs a child. `genre_tree.schema.json` drops its `children.minItems` rule for umbrellas, so older exports stay valid.

### Fixed

- **Agent directories**: Keep plans and scratch data out of Git while tracking the directory ignore rules.

## [0.63.2] - 2026-11-15

### Fixed

- Retire graph assignments without temporarily adding a second direct genre, preserving all merged evidence and assignment history for consumers that enforce singular membership.

## [0.63.1] - 2026-11-15

### Fixed

- Adopt API-kit 0.12.3 for authorized queryset-scoped detail lookups.
- Reuse the active graph read snapshot for nested reads without creating savepoints.

## [0.63.0] - 2026-11-15

### Breaking

- Move semantic graph imports and schema into the separate Python 3.12+ `the-music-tree-genre-graph` package. Consumers import from `the_music_tree_genre_graph`; Django storage remains in this package.

### Changed

- Prepare independent PyPI publication for the pure graph package using github-workflows v5.3.0, verified retries and its own tag policy. Require public dependency installation before the kit's GitHub Release.
- Bound the extracted pure graph dependency to its compatible 0.1 series, include standalone metadata and license, and verify wheel/sdist consumers outside the workspace on Python 3.12/3.14. The pure package is published independently on PyPI.
- Retain permanent graph identities, enforce dataset-owned closure endpoints, and diff staged closure rows with planner statistics. Use nonblocking snapshot reads and independently serialized writes.
- Publish retirement mappings and complete assignment archives atomically in SQL, retaining merged immutable evidence. Require per-track assignment revision tokens for edits and restoration; reject stale edits, conflicting decision content, inactive references and audit rewrites.

### Fixed

- Keep SQL graph publication compatible with Hear’s psycopg2 driver and SQLite versions supported by Django. Exercise both PostgreSQL drivers in CI and preserve deterministic evidence ordering in archived assignment sets.

## [0.62.0] - 2026-11-14

### Added

- Prepare a separate versioned semantic genre-graph contract with canonical entry/exit validation, typed regional memberships, scoped style expressions, selection and attribution normalization. Include bounded boundary provenance, shared-ancestry diagnostics, and structural replays of all 44 previously missed additional-child witnesses. Add separate Django storage with atomic graph replacement, stable concept keys, archived payloads and restorable attribution snapshots, SQL distinct selections/refinement, revision conflicts and locked read transactions. Database triggers invalidate membership tokens for bulk writes and track-deletion cascades; PostgreSQL transaction tests run separately in CI. Consumer imports and catalogue migrations remain to be connected.

## [0.61.0] - 2026-11-13

### Added

- The Gold genre-tree JSON Schema (`schemas/genre_tree.schema.json`) now lives here, next to the `CriteriaTreeImportSerializer` / `CriteriaTreeNodeSerializer` that implement its contract. `the_music_tree_genre_kit.serializer.model.criteria.input.tree_import.schema` exposes `GENRE_TREE_SCHEMA_PATH` and `load_genre_tree_schema()`. Test: the serializers' required fields are required by the schema.

## [0.60.2] - 2026-11-12

### Changed

- Pin `the-music-tree-api-kit` to `v0.12.2`, so 401 responses from consumers carry an RFC 6750 `WWW-Authenticate` challenge (`error="invalid_token"` on a rejected Bearer token). No genre-kit code change.

## [0.60.1] - 2026-11-12

### Fixed

- `CriteriaTreeNodeSerializer` no longer loses `primary_parents` / `secondary_parents` (and `children`) on non-empty lists: bump `the-music-tree-api-kit` to `v0.12.1`, where `AppListField` stopped turning every non-empty list into `None`. Covered by `tests/test_tree_node_serializer.py`, which fails on `v0.12.0` and passes on `v0.12.1`.

## [0.60.0] - 2026-11-11

Minor bump (below 1.0.0) because of the `### Breaking` Commons image change below.

### Breaking

- `AbstractGenreCriteria` now inherits `CommonsImage` (api-kit 0.12.0) and carries the five `image_*` columns. A consumer's concrete `Genre` must add `commons_image_complete_constraint("<app>_genre_image_complete")` to its own `Meta.constraints` and migrate the new columns.

### Added

- Tree import reads an optional `image` object (`url`, `page_url`, `author`, `license`, `license_url`) on each node, validated by api-kit's `CommonsImageSerializer`. The image is written on new and unlocked rows, and always rewritten on `is_manually_edited` rows (one `bulk_update`); a node without `image` clears it. An `*_image_complete` constraint violation maps to a validation error on `image`. Models without the columns are unaffected. Tests cover set, replace, remove, locked rows, invalid input and the DB backstop.

### Changed

- Pinned `the-music-tree-api-kit` to `v0.12.0`.

### CI

- Pin the shared release workflows to the lag-tolerant github-workflows commit 79c1362, so tag creation tolerates GitHub read-after-write delays.

## [0.59.0] - 2026-11-11

Minor bump (below 1.0.0) because of the `### Breaking` hook change below.

### Added

- `AbstractCriteriaManager.delete_instances(instances, actor=None)`: deletes any number of criteria in one
  set-based operation per owner. Primary children are spliced onto the deleted rows' primary parents across chains
  of deleted rows (a child left without a main parent promotes its first additional primary parent, or becomes a
  root), tracks move to their nearest surviving ancestor (or become genreless), and playlist rels, positions and
  lineage are fixed with a number of queries that depends on the number of criteria, never on the number of
  tracks. Tests cover multi-level stale chains, stale roots, regional multi-parent splices, locked descendants,
  position refill, hook payloads, query count independence and equivalence with sequential leaves-first deletes.

- `AbstractCriteriaManager.import_criteria_trees(user, trees, actor=None, dry_run=False, force=False)`: imports
  several trees (e.g. canonical and regional) in one transaction and returns the counts by `tree_name`.
  `import_criteria_tree` is now a thin wrapper over it. Tests cover moves in both directions in one run, a key
  present in both payloads, locked descendants, cross-tree name disambiguation, the per-tree stale guard, dry run,
  duplicate `tree_name` and query-count independence from the number of tracks.

### Changed

- A genre moved between trees is moved by one two-tree import: it keeps its pk, name and songs instead of being
  deleted from one tree and recreated in the other. The trees' stale passes run once, after every move is known,
  and the whole key-bearing import (match, one stale delete, bulk create, saves) is planned across all trees.
- `delete_instance` delegates to `delete_instances`, and the stale-row delete of a tree import (`_delete_stale_instances`)
  is one `delete_instances` call instead of one `delete_instance` per row with one `track.save()` per song. A tree
  import that drops many genres no longer fires per-song statement-level triggers once per song.

### Fixed

- A tree import that changes the primary parents of a matched genre now moves its tracks with it: they join the
  playlists of the ascendants it gained and leave those it lost, as `update_instance` already did. Before, the
  tracks stayed in the old ascendants' playlists and were missing from the new ones.

### Breaking

- `AbstractCriteriaManager._on_track_genre_cleared(track, actor=)` is replaced by the batch hook
  `_on_tracks_genre_moved(moves, actor=)`, called once before the tracks are updated with `{deleted_pk: new_genre_pk | None}`.
- `AbstractCriteriaManager._on_before_delete(instance, actor=)` is replaced by the batch hook
  `_on_before_delete_many(instances, actor=)`, called once with every deleted instance. Both new hooks run inside the
  delete transaction and are no-ops by default. Consumers overriding the old hooks (grow overrides `_on_before_delete`
  and `delete_instance`) must port them; hear overrides none of them.

## [0.58.0] - 2026-11-10

### Added

- `TrackPlaylistRel.genre`: nullable, denormalised copy of `track.genre` (migration `0014`), with a
  `(playlist, genre, position, id)` index built `CONCURRENTLY` (migration `0015`). It lets a consumer filter a
  playlist's members by genre from the rel table alone instead of probing the track table once per member.
  The kit never writes it: the consuming app backfills it and keeps it in sync when a track's genre changes.

## [0.57.0] - 2026-11-10

### Added

- `TrackPlaylistRel` index `tpr_playlist_position_idx` on `(playlist_id, position, id)` (migration `0013`, built `CONCURRENTLY` on PostgreSQL), matching the `ORDER BY position NULLS LAST, id` of the tracks list so a page walks the index and stops at its LIMIT instead of sorting every member of a large playlist. Consumers need no code change; building it on a large database is a deployment step.

### Changed

- Removed the graphify `merge=graphify` git attribute, which pointed at a machine-specific merge driver; the global agent-config freshness hook keeps the graph fresh.
- Removed the per-repo graphify `hook-guard` in `.claude/settings.json`; the global agent-config freshness hook replaces it.

## [0.56.1] - 2026-11-07

### Fixed

- `bulk_create_mti` no longer includes database-generated columns (`GeneratedField`) in its raw `INSERT`; a consumer model with one made every tree import fail with `DoesNotExist`. Covered by a generated column on the fixture `Criteria`.

## [0.56.0] - 2026-11-06

### Added

- Shared genre coverage parsing, primary-closure selection and prepared count summary serializers for consuming APIs.

## [0.55.0] - 2026-11-06

### Added

- Playlist tracks expose an overridable queryset hook before pagination and pass request context to nested serializers, with consumer filtering and context tests.

## [0.54.1] - 2026-11-06

### Changed

- Preserve complete release notes when Markdown examples contain version headings.

- Prepare releases through reviewed version and changelog changes; CI owns annotated tags and GitHub release publication while consumers keep pinning Git tags.

### Fixed

- Restored the canonical Apache 2.0 license text: a sentence in the "Work" definition had been altered, so GitHub did not recognize the license.

## [0.54.0] - 2026-11-04

### Added

- A tree import takes an optional `crossTreeSecondaryParents` list of `{"id": ref, "secondaryParents": [refs]}`, linking rows of the other tree to secondary parents in the imported one, e.g. a canonical genre to the regional genres it belongs to. The canonical import cannot set these links itself, since it runs before the regional rows exist. Each listed row's secondary parents in the imported tree are replaced; its secondary parents in its own tree are kept, and locked or excluded rows are left untouched. A regional import without the field keeps the existing links, but a canonical import clears them, so each canonical import must be followed by a regional import carrying the list. A list rather than a ref-keyed map, as request middleware rewrites nested keys to snake case. Covered by import tests (including descendant rejection and `dry_run` rollback) and serializer tests.

## [0.53.1] - 2026-11-04

### Fixed

- A tree import now moves a genre whose key left the other tree into the imported tree, instead of creating a namesake suffixed `"<name> (<id>)"` and flagged `has_name_conflict` until the other tree's next import deleted the old row. The genre keeps its pk, so references to it (song links) survive the move. Only unlocked, non-excluded pipeline rows without a locked descendant are moved; any other row still ends up in both trees until the old one is deleted, which re-parents and re-roots its locked descendants. Covered by an import test for a regional genre moving to the canonical tree.

## [0.53.0] - 2026-11-02

### Added

- Tree import rejects a scene split that isn't exactly one commercial and one underground child: when any child of a node has a `scene`, the node must have two children carrying the two scenes. Models with a `scene` field implement `scene_split_exception(parent_name, child_names)` (provided by `AbstractGenreCriteria`). Covered by import tests for a stray third child, a missing underground and two commercial scenes.

### Changed

- Share agent guidance and correct review assumptions about concrete models and migrations.

## [0.52.1] - 2026-10-29

### Fixed

- `summary_source_url` now accepts only `http`/`https` URLs, on both the tree-import node serializer and `AbstractGenreCriteria` (shared `HTTP_URL_VALIDATOR`); Django's default `URLField` schemes also allowed `ftp`/`ftps`, which clients reject. Consumers need to run `makemigrations` to record the new field validator. Tests cover `ftp:`/`javascript:` rejection and https, null and blank acceptance.

## [0.52.0] - 2026-10-28

### Added

- Optional `scene` (`commercial` | `underground`) on a genre tree-import node, stored on `AbstractGenreCriteria.scene`: marks a genre as the commercial or underground branch of its parent so clients can render it specially. Always rewritten from the import, even on a manually edited row, like `is_umbrella`. Tests cover set / rewrite / clear on a locked row and rejection of an unknown value.

## [0.51.1] - 2026-10-27

### Changed

- Updated `the-music-tree-api-kit` to v0.11.0, where a plain `save()` persists every changed field instead of only `updated_on`. Removed the obsolete workaround comment in `AbstractCriteriaManager` (the explicit `update_fields` there is still the cheaper write).

## [0.51.0] - 2026-10-26

### Changed

- `CriteriaFilterSet`'s `name` filter orders matches by relevance (exact, then prefix, then contains) instead of alphabetically, so a capped search page keeps short exact matches such as "Techno" ahead of "Acid techno". Test covers the ranking.

## [0.50.1] - 2026-10-26

### Fixed

- Reparenting a criteria no longer fetches each moved track's genre with its own query when ascendants are lost.

## [0.50.0] - 2026-10-26

### Fixed

- Reparenting a criteria with many tracks no longer times out: tracks gained by new ascendants are inserted with one position shift and one `bulk_create` per ascendant (`_bulk_prepend_track_rels`) instead of a full-playlist renumbering per track, and `update_positions_to_fill_deleted_ones` / `move_tracks_to_playlist_beginning` renumber with `bulk_update`. Tests cover position parity with per-track creation and constant query counts.

## [0.49.0] - 2026-10-22

### Added

- `AbstractGenreCriteria.is_umbrella`: tree-import nodes accept `is_umbrella` (an umbrella genre only groups sub-genres, so no track belongs to it directly). It is rewritten on every import, locked rows included, since the curation list is its source of truth. A node with `is_umbrella` and no children is rejected, as a leaf cannot be an umbrella. Tested via the import manager and the tree endpoint.

### Breaking

- Concrete `Genre` models need a migration adding `is_umbrella = BooleanField(default=False)`.

## [0.48.1] - 2026-10-20

### Fixed

- `CriteriaTreeNodeSerializer` rejects a node with `summary_source_url` set and a blank `summary` (`REQUIRED` on `summary`), so a tree import can no longer store attribution without the text it attributes. Tested.
- `bulk_create_mti` sizes insert chunks from the backend's `connection.features.max_query_params` (999 on SQLite), falling back to Postgres' 65535 only when the backend sets no limit. Large bulk inserts no longer overflow SQLite's parameter limit. Tested.

## [0.48.0] - 2026-10-20

### Added

- `AbstractGenreCriteria` gains `description` (`TextField`, Wikidata `schema:description`, English) and `summary_source_url` (`URLField`, set only when `summary` is the Wikipedia intro), both nullable. Tree nodes accept optional `description` and `summary_source_url` next to `summary`. Consumers must generate a migration for their concrete `Genre`.

### Fixed

- Tree import now saves `summary`, `description` and `summary_source_url` from each node on unlocked genre rows (previously `summary` was accepted but dropped); a node without a value nulls it. Locked (`is_manually_edited`) rows are untouched. Tested.

## [0.47.1] - 2026-10-19

### Fixed

- Tree import's post-apply check is scoped to the imported `tree_name`; a QID also present in another tree no longer fails it with "Post-apply state does not match the imported payload".

## [0.47.0] - 2026-10-15

### Added

- `Track` index on `(genre, uuid)` (`track_genre_uuid_idx`) for keyset pagination of a genre's tracks; the plain `genre_id` FK index is dropped as redundant (`db_index=False`). Migration `0012` builds and drops both `CONCURRENTLY` (non-atomic, Postgres) so the track table isn't locked; consumers must run `migrate`.

### Changed

- `the-music-tree-api-kit` repinned to v0.10.4.

## [0.46.2] - 2026-10-15

### Changed

- `Django` and `djangorestframework` are now ranges (`>=5.2.8,<5.3`, `>=3.15.1,<4`) instead of exact pins; `the-music-tree-api-kit` repinned to v0.10.3.

## [0.46.1] - 2026-10-14

### Changed

- Bump `the-music-tree-api-kit` to v0.10.2: its exception handler maps DRF `NotFound` to 404 (code 3001, `"code": "not_found"`, detail kept) and other unhandled DRF `APIException`s to their own status, so `tracks?from=<absent track>` returns 404 instead of 500 in consumers.

## [0.46.0] - 2026-10-14

### Added

- `PlaylistTracksActionMixin.tracks` accepts `?from=<track uuid>`: the list starts at that track's relation (inclusive) and keeps the play order (position ascending, unpositioned last, then pk), so a client can play a playlist from a given track in one request instead of walking pages. Returns 404 (`{"detail": "Track <uuid> is not in this playlist."}`) when the track is not in the playlist, and 400 (`{"from": ["Must be a track UUID."]}`) when the value is not a UUID. Without the param, behaviour is unchanged. Tests cover starting from the first, a middle and the last (unpositioned) track, an absent track, a malformed value and pagination.

## [0.45.0] - 2026-10-14

### Added

- `AbstractTrackManager._is_playable(instance)` hook (default `True`): criteria playlists only hold playable tracks. `create` skips the genre-playlist rels of an unplayable track; `update_instance` adds them when a track becomes playable and removes them (renumbering positions) when it becomes unplayable, and changes no rels on a genre change while unplayable. `_on_track_genre_changed` still fires on every genre change. Consumers whose tracks are always playable (hear-api) need no change. Tests cover each transition.

## [0.44.0] - 2026-10-13

### Changed

- `AbstractGenreCriteria` allows at most one `side="pop"` direct child per root again: saving a second one raises `AppValidationException` (`reference_invalid`) on `side`. `import_criteria_tree` checks the rule over the whole incoming tree before writing, and saves pop children last, so an import can move the pop role from one child to another. Re-saving the existing pop child, or adding a new one after the old one moves to core, still works. Consumers whose data has a root with several pop children must fix it before upgrading. Tests cover single saves and imports.

## [0.43.2] - 2026-10-13

### Improved

- `tracks_count_annotation` counts with `COUNT(*)`, letting Postgres use an index-only scan on the playlist index instead of reading every track-playlist row (about 2–3× faster on the cold genre tree).

## [0.43.1] - 2026-10-13

### Fixed

- Bump `the-music-tree-api-kit` to v0.10.1: `ForeignKeyFilter` errors (e.g. `parent` on criteria-playlist filtersets) are reported under the public query param instead of the internal ORM path.

## [0.43.0] - 2026-10-13

### Added

- `filtering/`: shared `CriteriaFilterSet`, `CriteriaPlaylistFilterSet`, `ManualPlaylistFilterSet`, `PlaylistFilterSet` and `CriteriaNameFilter`, previously duplicated in grow-api and hear-api. Requires api-kit 0.10.0.

### Fixed

- Manual-playlist and playlist `name` filters look up the `_name` column; the `name` property is not an ORM field.

## [0.42.0] - 2026-10-12

### Breaking

- `AbstractCriteriaPlaylist.parent`/`root` are no longer stored FKs: they are read-only properties derived from the criteria tree (`criteria.parent.criteria_playlist`, `criteria.root.criteria_playlist`), and `children` is a property querying `criteria__parent`. Consumers must add a migration dropping the `parent_id`/`root_id` columns, and replace `select_related`/filter paths on `parent`/`root` with `criteria__parent__criteria_playlist`/`criteria__root__criteria_playlist`.
- Removed `AbstractCriteriaPlaylistManager.update_instance_and_children_root`, `update_descendants_root`, `make_playlist_root` and its `update_instance` override, and `Fields.ROOT_DESCENDANTS`.

### Fixed

- The playlist tree no longer drifts from the genre tree when a tree import moves a criteria (the import's `update_fields`/bulk writes skipped the playlist save hooks, so a moved genre stayed under its old parent in the tree view). Regression test covers a move via `import_criteria_tree`.

## [0.41.0] - 2026-10-12

### Added

- `build_criteria_simple_serializer` now exposes `wikidata_id` (the genre's QID or `LOCAL:` key, `None` for non-genre criteria), resolved through the `genre` reverse accessor like `side`. Lets tree clients key per-root styling on a stable id.

## [0.40.0] - 2026-10-09

### Removed

- Dropped the unused `(user, title)` index on `Track` (migration `0011_remove_track_user_title_index`, `DROP INDEX CONCURRENTLY` on Postgres). It was never scanned, and the longest grow title (2701 bytes) sat 3 bytes under the btree row limit, so a longer one would have failed a whole songs import.

## [0.39.0] - 2026-10-08

### Changed

- `Track.title` max length raised from 256 to 2048 (migration `0010_track_title_len_2048`): real MusicBrainz titles run up to ~1060 chars. The kit owns no artist-name field, so `ARTIST_NAME_LEN_MAX` is consumer-side only.

### Breaking

- Consumers must set `TRACK_TITLE_LEN_MAX = 2048`, otherwise `makemigrations` sees a pending change in the kit app.

## [0.38.0] - 2026-10-08

### Removed

- The seed-song import: `AbstractTrackManager.import_seed_songs` (and its private `_bulk_update_genre_playlists` helper), `SongsImportMixin` (`songs/import`), and `SongSeedEntrySerializer` / `SongSeedFields` (`serializer/model/track/input/song_seed/`), with their tests. Only `grow-the-music-tree-api` used it, and it now owns a Postgres-specific bulk import of its own. `YoutubeUnplayableReason` stays.

### Breaking

- Consumers must drop `SongsImportMixin` from their track viewsets and stop calling `import_seed_songs` or importing `the_music_tree_genre_kit.serializer.model.track.input.song_seed`.

## [0.37.0] - 2026-10-07

### Breaking

- `import_seed_songs` / `songs/import` entries now require `musicbrainz_recording_id` (UUID), and the concrete track model must declare a `musicbrainz_recording_id` field (e.g. `UUIDField(null=True, unique=True)`), next to `youtube_video_id`. Importers must send the MusicBrainz recording MBID with every song.

### Changed

- `import_seed_songs` upserts on `musicbrainz_recording_id` instead of `youtube_video_id`: two recordings sharing a video become two tracks, and a recording whose video changes upstream keeps its track (uuid, plays, history, playlist positions) with the new `youtube_video_id`. An entry with no MBID match adopts an existing track with a null MBID and the same `youtube_video_id`, stamping the MBID onto it, so the first sync after upgrading backfills legacy rows in place. Stale deletion now removes any unlocked track matched by neither path. Covered by manager and serializer tests.

## [0.36.0] - 2026-10-03

### Added

- `import_seed_songs` / `songs/import` accept an optional, nullable `youtube_unplayable_reason` per entry (`not_found`, `not_embeddable`, `private`, `not_processed`, `region_whitelisted`; null = playable), exposed as `track.YoutubeUnplayableReason` choices. On a concrete track model declaring a `youtube_unplayable_reason` field it is written on insert and on matched-track update, an omitted or null value clearing a previous flag; models without the field are unaffected. Covered by serializer and manager tests.

## [0.35.2] - 2026-10-02

### Changed

- Bump `the-music-tree-api-kit` to `v0.9.1`. List endpoints now break default-ordering ties by `pk`, so OFFSET pages over rows with equal `created_on` no longer repeat or skip items.

## [0.35.1] - 2026-09-30

### Changed

- Bump `the-music-tree-api-kit` to `v0.9.0` (adds `StrictBooleanFilter`; invalid filter values now return a 400 `invalid_filter` instead of django-filter's `invalid`), so consumers pinning api-kit `v0.9.0` no longer hit a conflicting-URL resolution error.

## [0.35.0] - 2026-09-30

### Changed

- A criteria's tree is now identified by name instead of a behaviour flag: `AbstractCriteria.tree_name` (`CriteriaTreeName`: `canonical` | `regional`, default `canonical`) replaces the `allows_multiple_primary_parents` column. `allows_multiple_primary_parents` remains as a read-only property (`tree_name == regional`), so the parent invariants are unchanged; the "child of a criteria allowing multiple primary parents" error now reports on `tree_name`. Tests updated, plus a `tree/` 400 test for a missing or unknown `tree_name`.

### Breaking

- `allows_multiple_primary_parents` column replaced by `tree_name`: consumers need a migration (map `true` to `regional`, `false` to `canonical`).
- `tree/` takes a required `treeName` query parameter (`canonical`/`regional`) instead of `allowsMultiplePrimaryParents`, and returns a 400 `REQUIRED` otherwise.
- `tree/import` (`CriteriaTreeImportSerializer`) requires `tree_name` instead of `allows_multiple_primary_parents`.
- `AbstractCriteriaManager.build_criteria_tree` and `import_criteria_tree` take `tree_name` instead of `allows_multiple_primary_parents`.
- The simple output serializer emits `tree_name` instead of `allows_multiple_primary_parents`. The `ALLOWS_MULTIPLE_PRIMARY_PARENTS` constants on `Fields`, input `Fields`, tree-import `Fields` and `CriteriaOutputFieldKey` are renamed to `TREE_NAME`.

## [0.34.0] - 2026-09-28

### Added

- `AbstractGenreCriteria.is_unaccepted_root`: tree import copies the node's new optional `is_unaccepted_root` flag onto the row. The pipeline sets it on canonical roots it hasn't accepted yet, so a new root lands in the tree flagged for admin review instead of failing the nightly run. The flag is recomputed on every import of an unlocked row, so it clears once the pipeline gives the node a parent. A locked row (`is_manually_edited`, e.g. an admin accepted it) keeps its state. Covered by an import test.

### Changed

- `AbstractCriteriaManager._model_has_name_conflict_field()` is replaced by a generic `_model_has_field(name)`.

### Breaking

- New `is_unaccepted_root` column on `AbstractGenreCriteria`: consumers need a migration adding it.

## [0.33.0] - 2026-09-27

### Added

- `PlaylistTracksActionMixin` (`view/viewset/playlist/`): adds a paginated `GET {uuid}/tracks/` action to a playlist viewset. It lists the playlist's track relations in play order (position ascending, unpositioned last) through the consumer's `track_playlist_rel_serializer_class`, eager-loaded through its `setup_queryset`, so the cost scales with the page rather than the playlist. Covered by an endpoint test.
- `tracks_count_annotation()` (`criteria/track_playlist_rel/`): a correlated per-playlist track count for `.annotate(...)`, shared by the consumers' list and detail serializers.

### Changed

- `TrackPlaylistRel` has a unique `(playlist, track)` constraint (`uniq_track_playlist_rel`). Migration `0009` first deletes the existing duplicates: it keeps the lowest position, then the earliest `created_on`. It then renumbers each playlist's positions 1..n in their current order. Covered by migration and constraint tests.

### Fixed

- `import_seed_songs` now shifts the existing positions of a playlist before inserting new tracks at the top. Re-importing used to leave duplicate positions. Covered by a regression test.
- `transfer_direct_tracks_to_criterialess_playlist` drops the rels of tracks that are already in the criteria-less playlist instead of moving them, which created duplicate `(playlist, track)` pairs. Covered by a regression test.
- `import_seed_songs` no longer creates a duplicate rel when several entries share a `youtube_video_id` and change the same track's genre. Each track's playlists are diffed against its original genre once. Covered by a regression test.

### Breaking

- Inserting the same track into a playlist twice now raises `IntegrityError` (the `uniq_track_playlist_rel` constraint above). Consumer code or tests that did so must stop.

## [0.32.1] - 2026-09-27

### Fixed

- The criteria simple serializer's `setup_queryset` no longer tries to join `genre` when handed a queryset of a concrete criteria subtype (e.g. `Genre`), which raised a `FieldError` (500) on consumers' genre/tag lists. Covered by a regression test.

## [0.32.0] - 2026-09-27

### Added

- `build_criteria_simple_serializer` and `build_criteria_playlist_minimum_serializer` now return serializers with api-kit's `EagerLoadingMixin` and declare the relations they read in `setup_queryset(queryset, prefix="")`. For criteria that's `parent`, `genre` (for `side`), and the primary and secondary parents. For a playlist it's `criteria` and `type`. Consumer serializers nest them by delegating under the relation prefix, which removes the per-row queries in list endpoints. Covered by query-count tests.

### Changed

- Requires `the-music-tree-api-kit` v0.8.0.

## [0.31.0] - 2026-09-26

### Breaking

- Track archiving moves out of the kit (it is a hear-only concept):
  - `Track.archived` is dropped by migration `0008_remove_track_archived`. A consumer that archives
    must copy the column into its own model first (migration with `run_before` 0008).
  - `AbstractTrackPlaylistRelManager.archive_instances_of_track`/`unarchive_instances_of_track`
    are removed.
  - `TrackMixin.tracks_not_archived*`/`tracks_archived_count` are replaced by
    `tracks_sorted`/`tracks_count`; `track_mixin.Fields.TRACKS_NOT_ARCHIVED_*` become `TRACKS_*`
    and `TRACKS_ARCHIVED_COUNT_*` is removed.
  - `build_criteria_detailed_tracks_fields` drops its `tracks_archived_count_field_name` argument.
  - `Playlist.tracks_not_archived_dict_by_position` is renamed `tracks_dict_by_position`.

### Added

- `AbstractTrackManager._on_updated(old, updated)` hook, called inside `update_instance`'s
  transaction, so consumers can react to a track update (e.g. hear's archive bookkeeping).

## [0.30.0] - 2026-09-26

### Breaking

- `AbstractGenreCriteria` gains a `has_name_conflict` column: consumers must add a migration for
  their concrete `Genre`.

### Changed

- `import_criteria_tree` no longer fails the whole run when a genre's name is already taken
  (case-insensitively) by another criteria of the same user, e.g. a regional genre sharing a
  canonical genre's name. The row is imported as `"<name> (<wikidata_id>)"` and flagged
  `has_name_conflict=True` for admin review; the flag is recomputed on each import of an
  unlocked row, and an admin rename (which locks the row) survives later imports. Tested.

## [0.29.5] - 2026-09-26

### Fixed

- Giving a genre to a genreless track no longer fails when the track has no genreless-playlist rel
  (pre-0.29 data, tolerated before the multi-parent refactor). Tested.

## [0.29.4] - 2026-09-25

### Fixed

- `import_criteria_tree` no longer times out on a full-size tree (e.g. grow staging's 1712-genre
  canonical tree took >120s): the ascendant-lineage rebuild now loads the owner's primary-parent
  graph once and computes every affected row's lineage in memory, with one delete and one bulk
  insert instead of per-row queries. Same rows and degrees; the multi-parent import test now also
  asserts degrees.

## [0.29.3] - 2026-09-25

### Fixed

- `import_seed_songs` no longer times out when many existing tracks change genre (e.g. thousands of
  genreless tracks being re-assigned): their playlist moves are batched, with one delete and one position
  renumber per touched playlist, instead of a whole-playlist position shift per track and playlist.
  Resulting positions are unchanged.

## [0.29.2] - 2026-09-25

### Fixed

- Tree import node `id` now accepts synthetic `LOCAL:<slug>` keys (as emitted by the pipelines for grouping
  nodes) in addition to Wikidata QIDs; they were rejected with `Enter a valid value`.

## [0.29.1] - 2026-09-25

### Fixed

- Keyed genre import now adopts legacy rows imported before nodes carried an `id`: an unmatched
  key claims the same-scope `source=pipeline`, non-manually-edited row with the same name
  (case-insensitive) and NULL `wikidata_id`, setting its `wikidata_id`, instead of creating a
  duplicate (or failing on the case-insensitive name constraint) and stale-deleting the original.
  Consumers must backfill `source=pipeline` on those legacy rows for them to be adopted.

## [0.29.0] - 2026-09-25

### Added

- Multiple parents on `AbstractCriteria` (genres and tags): `allows_multiple_primary_parents` flag, `additional_primary_parents` and `secondary_parents` (self M2Ms, auto through tables). `parent` stays the main primary parent (root, side, playlist tree). Tracks flow into every primary parent's playlist and its ascendants', never through secondary parents. Invariants enforced on create/update/import (`AppValidationException`): additional primary parents need the flag and a `parent`, children of a flag-true criteria must be flag-true, no self/duplicate/cross-type links, no cycle across all three edge sets.
- `primary_parents` property and `primary_ascendants()` on `AbstractCriteria`; `ascendants` now holds every primary ascendant (minimum degree), secondary parents excluded.
- Simple output serializer exposes `allows_multiple_primary_parents`, `primary_parents`, `secondary_parents`.
- Tree import nodes accept optional `primary_parents` / `secondary_parents` (wikidata id or name refs, resolved against all the user's rows; unknown ref → `REFERENCE_INVALID`). On a top-level node the first primary ref becomes `parent`. Tested.

### Changed

- Track propagation, lineage refresh and delete use the primary graph: a genre change or primary-parent change only adds/removes tracks on gained/lost paths; deleting a criteria splices it out, its primary children inheriting its primary parents (first one promoted to `parent`).
- `bulk_create_mti` marks inserted instances as saved (`_state.adding = False`).

### Breaking

- Consumers must run `makemigrations` (new column and two through tables on their concrete `Criteria`).
- Tree import payload requires `allows_multiple_primary_parents`; import matches and stale-deletes only rows with that flag. Import the single-primary-parent tree first. List payloads are no longer accepted.
- `build_criteria_tree(user, *, allows_multiple_primary_parents)` and `GET tree/?allowsMultiplePrimaryParents=true|false` now require the flag.
- Removed `AbstractCriteriaManager.get_common_ascendant`, `AbstractCriteriaPlaylistManager.update_ascendants_tracks`, `add_tracks_to_instance_and_ascendants_until_criteria_limit` and `remove_tracks_from_instance_and_ascendants_until_criteria_limit`. Drop the `update_ascendants_tracks` call from `_on_parent_changed`; the kit's `update_instance` now moves tracks itself.
- Tags have no track link, so a track tied directly to a tag playlist is removed from every lost ascendant when a tag's primary parents change.

## [0.28.0] - 2026-09-25

### Added

- `CriteriaSource` (`pipeline`/`app`/`admin`) on `AbstractGenreCriteria`, defaulting to `app`. A
  pipeline import (`import_criteria_tree`) only deletes stale `source=pipeline` rows that are not
  manually edited, so app-created and admin-edited genres always survive a reimport.
- `ImportRun` model, tracking `started_at`/`finished_at`/`status`/`created_count`/`updated_count`/
  `deleted_count`/`user` per import. Genres matched or created during an import get a
  `last_seen_run` FK, which scopes stale-delete to rows the current run didn't touch, so runs can
  be diffed against each other.
- `import_criteria_tree` now requires every node (including nested children) to carry a non-empty
  `id` (a real wikidata QID or a synthetic key); a node without one raises
  `AppValidationException` (`FieldValidationErrorCode.REQUIRED`) and the whole import is rejected.
  Matching happens by key only, closing the historical path where a key-less node produced
  NULL-id duplicates on reimport.
- `dry_run` and `force` params on `import_criteria_tree`. `dry_run` runs the full plan/apply
  inside the existing transaction and rolls it back, returning the would-be counts and writing
  nothing (no rows, no `ImportRun`). `force` bypasses the new stale-delete size guard.
- Stale-delete size guard: an import that would delete more than
  `settings.CRITERIA_TREE_IMPORT_STALE_DELETE_MAX_FRACTION` of existing `source=pipeline` rows
  raises `AppValidationException` (`FieldValidationErrorCode.DEFAULT`) unless `force=True`.
- Drift check after apply: compares the post-apply row count for the imported keys against the
  number of keys in the payload and raises on mismatch.
- `unique_wikidata_id_per_user` constraint on `Genre` (`wikidata_id`, `user`, where
  `wikidata_id` is not null) and a case-insensitive `unique_name_per_user` constraint on
  `Criteria` (`Lower(name)`, `user`), closing the case-insensitive duplicate names that the old
  case-sensitive constraint let through. Migrations `0007_importrun` (this package) and the
  consumer's own migration for the constraint change.

### Breaking

- Consumers must add `id` to every node of any tree they pass to `import_criteria_tree` — a
  payload with a key-less node (at any depth) is now rejected outright.
- Consumers with existing rows must backfill `source` and resolve any case-insensitive duplicate
  names before applying the new `unique_name_per_user` constraint (see below); the constraint
  migration will fail on live conflicting rows.
- A pipeline reimport now only touches `source=pipeline` rows; a consumer relying on reimport to
  clean up `source=app`/`source=admin` rows must migrate that cleanup elsewhere.
- A reimport that deletes more than half of existing pipeline rows in one call now requires
  `force=True`.

### Data migration strategy for existing consumer rows (grow-api, hear-api)

Existing rows predate `source` and `last_seen_run`, so each consumer's own migration must:

1. Backfill `source`: rows with a `wikidata_id` (or otherwise known to originate from the pipeline
   import) get `source=pipeline`; rows created directly by end users get `source=app`;
   `is_manually_edited` rows get `source=admin`.
2. Resolve case-insensitive name collisions *before* adding the new `unique_name_per_user`
   constraint. Legacy NULL-id duplicates (created by the pre-fix import bug) are the main expected
   source of collisions — deduplicate/reparent those via the existing reparenting path first,
   rather than deferring or weakening the constraint, so the constraint can be added outright.
3. `nulls_distinct=False` on `unique_name_per_user` is safe to keep on Postgres 15+ (both
   grow-api's and hear-api's production databases) since `supports_nulls_distinct_unique_constraints`
   is a Postgres 15+ feature; it correctly makes ownerless/reference rows (`user IS NULL`) collide
   by name too, unlike this package's own SQLite-backed test fixtures, which had to drop it (SQLite
   has no support for `nulls_distinct` constraints and Django silently skips creating the index at
   all rather than erroring).

## [0.27.0] - 2026-09-25

### Removed

- `GenreSeedTreeMixin` (`tree/load-seed`), `SongSeedTreeMixin` (`songs/load-seed`), `SongSeedImportSerializer` and the bundled `data/` fixtures (`prototype_genre_tree.json`, `song_seed.json`, `DATA_DIR`). Genre data now comes only from the pipeline import and admin edits; `songs/import` (`SongsImportMixin`) is unchanged. Load-seed tests removed.

### Breaking

- Consumers must drop `GenreSeedTreeMixin` / `SongSeedTreeMixin` from their viewsets and any `the_music_tree_genre_kit.data.DATA_DIR` reference.

## [0.26.0] - 2026-09-25

### Added

- `Track`, `Playlist` and `TrackPlaylistRel` now accept a null `user` (migration `0006_nullable_user`). A null owner marks ownerless, shared rows. Tested.

### Changed

- Bumped `the-music-tree-api-kit` pin to `v0.7.0`, picking up the `get_owner` seam.
- Criteria tree build/import, seed-song import and `CriteriaField` name lookups now scope by `get_request_owner(request)` instead of `request.user`, so a viewset overriding `get_owner` to return `None` reads and writes ownerless rows.

## [0.25.0] - 2026-09-24

### Changed

- Bumped `the-music-tree-api-kit` pin to `v0.6.0`, picking up `AppModelViewSet._get_manager_write_kwargs`.

## [0.24.0] - 2026-09-24

### Added

- `AbstractGenreCriteria` gains `is_manually_edited` and `is_excluded` flags. Once set, `AbstractCriteriaManager.import_criteria_tree` skips overwriting `parent`/`_name`/`side` on a manually-edited row and skips both recreating and deleting an excluded `wikidata_id` (its children still import normally otherwise) -- an admin edit made through CRUD now always survives the next pipeline sync instead of being silently overwritten.
- `update_instance`/`delete_instance`/`import_criteria_tree` (criteria side) and `create`/`update_instance`/`delete_instance`/`import_seed_songs` (track side) now accept an `actor` parameter, threaded through to the existing `_on_created`/`_on_parent_changed`/`_on_renamed`/`_on_bulk_created` hooks and to a new `_on_track_genre_changed` hook, so a consumer app can log who made a change (pipeline vs. a named admin) without any change to the import logic itself.
- `AbstractTrackManager.import_seed_songs` is now an upsert by `youtube_video_id` (mirroring `import_criteria_tree`'s `wikidata_id` upsert) instead of a wipe-and-recreate: a matched track is updated in place, an unmatched one is deleted, a new one is inserted. On a concrete track model that declares `is_manually_edited` (e.g. a video-linkable subtype), a locked track keeps its current `genre` across the import and is exempt from stale deletion, while its `title` still refreshes.

### Breaking

- `AbstractGenreCriteria` subclasses require a new migration for `is_manually_edited`/`is_excluded`.

## [0.23.4] - 2026-09-23

### Fixed

- `import_seed_songs`'s per-song `instance.artists.set([...])` loop now writes all artist links
  in a single `bulk_create` against the auto-generated `Track.artists.through` model, matching
  the pattern already used for `TrackPlaylistRel`. On large imports this was one of the
  O(n) costs pushing `grow-the-music-tree-api`'s `/songs/import` endpoint toward gunicorn's/
  Cloudflare's request timeout. The per-song `Track.save()` loop is unchanged: Django's
  `bulk_create` has never supported multi-table-inherited models, and `Track` is one, so this
  remains a permanent ceiling, not something this fix addresses. Extended
  `test_import_seed_songs_large_batch` with a query-count guard asserting exactly one query
  touches the M2M through table.

## [0.23.3] - 2026-09-22

### Fixed

- `AbstractCriteriaPlaylistManager.bulk_create_for_criteria` raised `KeyError` on a partial
  criteria-tree reimport where a new node's parent and/or root criteria already existed in the
  DB (so it wasn't part of the current bulk-create batch). Parent/root resolution now falls back
  to a DB lookup when the in-memory batch doesn't have it. Added a regression test covering a new
  node reimported under a pre-existing root.

## [0.23.2] - 2026-09-22

### Fixed

- `import_criteria_tree`'s stale-genre/criteria deletions now route through `delete_instance`
  (leaves first) instead of a raw bulk `.delete()`. The bulk delete bypassed `_on_before_delete`,
  so a track still referencing a since-removed criteria (`Track.genre` is `on_delete=DO_NOTHING`)
  raised an unhandled `IntegrityError` on reimport. Tracks now reparent up to the nearest
  surviving ancestor, or hand off to the criteria-less playlist once a stale root is reached,
  the same as an explicit one-off delete. Added `_delete_stale_instances` to
  `AbstractCriteriaManager` and a regression test covering a track reparented off a bulk-deleted
  stale genre.

## [0.23.1] - 2026-09-18

### Fixed

- `import_criteria_tree`: a node with no `id` now falls back to matching an existing row by
  name (unique per user regardless of parent) instead of always inserting fresh, so repeat
  imports of an id-less tree (no `wikidataId`s at all, e.g. a consumer's bundled seed tree)
  stay idempotent instead of hitting `unique_name_per_user` on every reimport.
- The `IntegrityError` → `AppValidationException` translation in `AbstractCriteria.save()` and
  `import_criteria_tree` no longer depends on the raised error's text containing the
  constraint's own name -- that only holds on Postgres. SQLite's `UNIQUE constraint failed`
  message lists column names instead, which previously let a genuine duplicate-name collision
  propagate as a raw `IntegrityError` (a 500 for API consumers) rather than the intended 400.

## [0.23.0] - 2026-09-18

### Added

- Optional `id` (wikidata QID, e.g. `"Q9759"`) field on genre tree-import nodes. Malformed QIDs are rejected; a duplicate `id` anywhere in the tree (not just among siblings) raises the same `TREE_VALUE_DUPLICATE` error as a duplicate name.

### Changed

- Genre tree import now merges by wikidata `id` instead of always deleting and recreating: a node whose `id` matches an existing genre updates that row in place (pk preserved), a node with an absent or unmatched `id` is created fresh, and only previously wikidata-tagged genres absent from the new import are deleted — genres without a `wikidata_id` survive untouched. Tag import (no `wikidata_id` field on the model) is unaffected and keeps the previous delete-and-recreate behavior.

## [0.22.0] - 2026-09-17

### Changed

- `songs/import` now returns `{"imported": <count>, "skipped": <count>}` instead of an empty body, matching the richer response `genres/tree/import/` already gives callers to verify a bulk import's outcome.

## [0.21.0] - 2026-09-17

### Improved

- `TreeField.run_validation`'s explicit recursive descent into each node's children is now the only pass that fully validates a node's descendants: `CriteriaTreeNodeSerializer.validate_children` no longer independently re-validates every descendant subtree too, which previously made tree-import validation cost compound with tree depth (every subtree was fully validated once per ancestor level). Also removed a dead `copy.deepcopy` of the remaining subtree at every recursion level in `TreeField.run_validation`, which compounded the same cost and could exhaust Python's recursion limit on deep trees.
- `bulk_create_mti`'s per-table-level raw insert now issues real multi-row `INSERT ... VALUES (...), (...), ...` statements (chunked to stay under Postgres's bound-parameter limit) instead of `cursor.executemany()` with a single-row statement, which issued one round-trip per row.

## [0.20.0] - 2026-09-17

### Improved

- `import_criteria_tree` now bulk-inserts `Criteria`/`Genre` node rows via raw SQL instead of creating them one-by-one, working around Django's `bulk_create` refusing multi-table inherited models. Node rows are built in memory (client-generated UUID PKs kept consistent across each MTI table level) and inserted in one statement per table level, cutting node creation down from O(N) queries to O(levels) for a tree of N nodes.
- Added `AbstractCriteriaManager._on_bulk_created` hook, fired once with the full batch of created instances after `import_criteria_tree`'s bulk insert (parallel to the existing per-instance `_on_created` hook used by `create()`).
- Added `AbstractCriteriaPlaylistManager.bulk_create_for_criteria`, a bulk-insert counterpart to per-instance `CriteriaPlaylist` creation, meant to be called from a consumer's `_on_bulk_created` override to avoid a per-row playlist creation query during criteria tree import.

## [0.19.0] - 2026-09-17

### Improved

- `import_criteria_tree` now batches all ascendant `CriteriaLineageRel` rows into a single `bulk_create` call instead of inserting them one-by-one per ancestor per node, cutting O(N·D) lineage inserts down to O(1) queries for a tree of N nodes at depth D. Node (`Criteria`/`Genre`) rows are still created individually, since Django's `bulk_create` doesn't support multi-table inherited models.

## [0.18.0] - 2026-09-11

### Changed

- **Breaking:** renamed the "example" seed-tree/seed-songs demo feature to "seed" terminology, since loading it replaces a user's *entire* criteria tree or song set rather than merely adding examples. Affects public URL paths and Python identifiers consuming apps import directly:
  - `GenreExampleTreeMixin` → `GenreSeedTreeMixin` (`view/viewset/genre/GenreExampleTreeMixin.py` → `GenreSeedTreeMixin.py`), action route `tree/load-example` → `tree/load-seed`.
  - `SongExampleTreeMixin` → `SongSeedTreeMixin` (`view/viewset/track/SongExampleTreeMixin.py` → `SongSeedTreeMixin.py`), action route `songs/load-example` → `songs/load-seed`.
  - `AbstractTrackManager.import_example_songs` → `import_seed_songs`.
  - `SongExampleFields` → `SongSeedFields`; `SongExampleImportSerializer` → `SongSeedImportSerializer` and `SongExampleEntrySerializer` → `SongSeedEntrySerializer`, module path `serializer/model/track/input/song_example/` → `.../song_seed/`.
  - Bundled fixture `data/song_example.json` → `data/song_seed.json`.
  - JSON payload field names (`songs`, `title`, `artist`, `youtube_video_id`, `genre_name`) are unchanged — this is a pure identifier/path rename, not a wire-format change.

## [0.17.0] - 2026-09-11

### Changed

- `AbstractGenreCriteria` no longer enforces that at most one direct child of a root may have
  `side="pop"` — a root may now have zero, one, or several pop children on save. Placement
  (`side="pop"` only valid on a root's direct child) is still validated.

## [0.16.0] - 2026-09-11

### Added

- `SongsImportMixin` (`songs/import`, `POST`): accepts an arbitrary flat list of
  `{"title", "artist", "youtube_video_id", "genre_name"}` entries and replaces the current user's
  tracks, delegating to `AbstractTrackManager.import_example_songs` — the same manager method
  `SongExampleTreeMixin`'s fixture-based `songs/load-example` already uses, just fed from the
  request body instead of a bundled fixture file. The two mixins coexist on a track viewset.

## [0.15.0] - 2026-09-02

### Changed

- Adopted strict Gitflow: `develop` is now the default branch and integration point for
  `feature/*`, `fix/*`, and `chore/*` branches; `main` only receives merges from `release/*` and
  `hotfix/*` branches, each tagged on merge. See `CONTRIBUTING.md`.

### Added

- `AbstractCriteria` gains an optional `summary` `TextField` (`null=True, blank=True`), shared by
  every criteria type (genre and tag alike) — a short standalone blurb, distinct from any future
  detailed genre content. Exposed through `build_criteria_simple_serializer` and settable via
  `CriteriaTreeNodeSerializer` tree import input.

## [0.14.2] - 2026-09-01

### Fixed

- `AbstractCriteria.is_descendant_of` now compares ascendants by `pk` instead of `==`. Django's `Model.__eq__` also requires `_meta.concrete_model` to match, so when the serializer's bound instance is a concrete MTI subtype (e.g. `Genre`) but the `.parent` FK chain walk yields base `Criteria` rows, the equality check silently returned `False` even on matching primary keys — letting `DescendantAwareField` accept a cyclic `parent` reference it should reject.
- `AbstractCriteriaManager._refresh_ascendants_of_instance` now detects and raises on a cyclic `parent` chain instead of looping forever, as defense-in-depth if a cycle is ever persisted despite the validation fix above.

## [0.14.1] - 2026-09-01

### Fixed

- `build_criteria_simple_serializer` now resolves `side` for base-`Criteria`-model
  callers (the common case in consumer apps, since `side` moved off `Criteria` in
  0.14.0) via the concrete `Genre` MTI subtype's reverse `genre` accessor, instead of
  omitting it — previously each consumer had to hand-roll this resolution itself, and
  more than one did so with a bug (reading `side` directly off the base `Criteria`
  instance, which doesn't have that attribute). Added `CriteriaSideSerializerMixin`
  (`the_music_tree_genre_kit.serializer.model.criteria.output.side`) so consumers'
  other hand-written criteria serializers (e.g. a detailed serializer) can reuse the
  same resolution instead of duplicating it.

### Changed

- Renamed the `test.yml` GitHub Actions workflow to `validate.yml`.
- Configured the validation workflow to run on pushes to `main` and `develop`, in addition to pull requests targeting these branches.
- Replaced the placeholder entries in `data/song_example.json` with 445 real songs (title, artist, YouTube video ID, genre name) derived from the `bronze_ingestion` MusicBrainz pipeline's silver-layer output.
- Renamed `data/genre_example_tree.json` to `data/prototype_genre_tree.json` (and `GenreExampleTreeMixin.example_tree_filename` to match) to reflect its actual role as the prototype demo's genre tree fixture.

## [0.14.0] - 2026-08-31

### Changed

- **Breaking:** `side` is no longer a column on `AbstractCriteria` — it has moved to a new
  `AbstractGenreCriteria` abstract mixin, meant to be combined via real Django multi-table
  inheritance with a consumer's concrete `Criteria` model to form its concrete `Genre` model
  (`class Genre(AbstractGenreCriteria, Criteria): ...`, mixin listed first, same convention as
  `AbstractCriteriaPlaylist`/`AbstractManualPlaylist`). "Side is genre-only" is now enforced by
  the schema itself — `Tag`/plain `Criteria` rows simply have no `side` column — instead of the
  old runtime `_validate_side()` type-check, which was bypassable via `.update()`,
  `bulk_create()`, raw SQL, or fixtures. The mixin still re-validates the two rules MTI can't
  express structurally: `side="pop"` is only valid on a root criteria's direct child, and only
  one direct child of a root may have `side="pop"`. Consumers must define this `Genre` MTI
  subclass themselves (out of scope for this package); their existing `Genre` proxy models will
  need converting.
- Repurposed the dead `GenreManager`/`TagManager` placeholders into `AbstractGenreManager` and
  `AbstractTagManager` (`django.db.models.Manager` subclasses): `get_queryset()` scopes to the
  matching `CriteriaType`, and `_get_criteria_type()` returns it for creation.
- `AbstractCriteriaManager.build_criteria_tree`/`import_criteria_tree` now check whether the
  manager's model actually declares a `side` field before reading/writing it, so they keep
  working for non-`Genre` criteria managers (which no longer have `side` at all).
- `build_criteria_simple_serializer` now only includes `side` in its output fields when the
  given `criteria_model` declares it.

## [0.13.0] - 2026-08-31

### Changed

- `AbstractCriteria.side` now uses `AppCharField` (same params) instead of a raw `models.CharField`, matching the kit's other text columns. `_validate_side()` now also rejects setting `side` on a non-genre criteria (`self.type_id != CriteriaTypePks.GENRE`), raising `AppValidationException` with `field_validation_error_code=DEPENDENCY_MISSING` — previously only tree-position and pop-sibling-uniqueness were enforced, so a `Tag` could be given a `side` value through the manager/ORM.

## [0.12.0] - 2026-08-28

### Changed

- Repinned `the-music-tree-api-kit` to `v0.5.0`, which adds the shared `add_loopback_hosts`
  helper. Because uv rejects two different git refs for the same package, consumers cannot
  pin api-kit `v0.5.0` directly while this kit still pins `v0.4.0`; this bump unblocks
  `hear-the-music-tree-api` and `grow-the-music-tree-api` adopting the helper. No genre-kit
  behaviour changes.

## [0.11.0] - 2026-08-27

### Changed

- `AbstractTrackManager.import_example_songs` is now efficient at any input size, not just the small hand-curated fixture it was originally built for: the user's criteria are fetched once into an in-memory dict instead of one query per song, artist names are deduplicated across every entry before a single call to `get_artists_list_from_names_after_potential_creation` instead of one call per song, and every ancestor-genre `TrackPlaylistRel` is `bulk_create`d in one shot from ancestor chains walked in Python instead of one `.create()` per ancestor per track. The `Track` row itself still needs one `save()` per song (Django's `bulk_create` doesn't support multi-table inherited models, and every concrete `Track` subclass is one), but no longer pays per-row nested-transaction or immediate playlist-write overhead. Wipe-then-seed and skip-unmatched-genre semantics are unchanged; added coverage for a multi-level genre chain and a several-hundred-entry batch.

## [0.10.0] - 2026-08-27

### Changed

- `data/genre_example_tree.json`: restructured to exercise the `side` (core/pop) field added in v0.8.0 — each root except Classical now has one direct child marked `side: "pop"` carrying its mainstream/pop-crossover subgenres (e.g. Electronic → Electropop, Rock/Metal → Pop Rock), and a new top-level `Mainstream Pop` root was added with its own subtree of mainstream pop subgenres. The root is named `Mainstream Pop` (not `Pop`) to match the frontend's `CENTER_NODE_NAME` requirement for `GenreTreeWheelRadialPopCore`. `World`'s K-Pop/J-Pop moved from `Asian` into the new `World Pop` pop-side child; `Asian` now carries Enka/Bollywood instead.

## [0.9.0] - 2026-08-26

### Added

- Generic "load example songs" mechanism, mirroring the existing genre-example-tree mechanism: `AbstractTrackManager.import_example_songs(user, data)` wipes the user's existing tracks and seeds new ones from a flat list of `{title, artist, youtube_video_id, genre_name}` entries, matching each entry's `genre_name` case-insensitively against the user's own criteria (unmatched entries are skipped, never creating a genre-less track) and resolving/creating the artist via `settings.ARTIST_MODEL`'s manager. `SongExampleTreeMixin` (`view/viewset/track/SongExampleTreeMixin.py`) exposes this as a `songs/load-example` POST action for a track viewset, reading `song_example.json` from `settings.DATA_DIR`, with an `on_example_songs_loaded` hook for app-specific side effects. Ships a bundled `data/song_example.json` fixture — its 15 entries are hand-authored placeholders (including placeholder `youtube_video_id` values) pending a real MusicBrainz-derived export.
- `build_criteria_detailed_tracks_fields` (`serializer/model/criteria/output/detailed_tracks.py`): returns a dict of DRF field instances (a nested track list plus not-archived/archived counts) sourced from `TrackMixin`'s properties, for a consumer's `CriteriaDetailedSerializer` to assign as class attributes alongside its own app-specific fields. Prepares grow's (and eventually hear's) detailed-output `tracks`/`tracks_count`/`tracks_archived_count` fields to be sourced from the kit instead of hand-duplicated per app.
- `build_criteria_playlist_minimum_serializer` (`serializer/model/criteria/playlist/output/minimum.py`): a drop-in serializer-class builder for `CriteriaPlaylist`'s minimum output, mirroring `build_criteria_minimum_serializer`.

## [0.8.0] - 2026-08-26

### Added

- `side` field (`core`/`pop`) on `AbstractCriteria`, meaningful only for a root's direct children. Validates placement (pop only on a root's direct child) and uniqueness (at most one pop child per root), and is threaded through tree import/export and the `simple` output serializer.

## [0.7.2] - 2026-08-25

### Changed

- Repin `the-music-tree-api-kit` to `v0.4.0`, which adds the shared `CamelToSnakeMiddleware`.

## [0.7.1] - 2026-08-24

### Changed

- Repin `the-music-tree-api-kit` to `v0.3.0`, which includes the shared `HostValidationMiddleware`.

## [0.7.0] - 2026-08-22

### Added

- Concrete `TrackPlaylistRel` model and `TrackPlaylistRelManager` (`the_music_tree_genre_kit.criteria.track_playlist_rel`), `AbstractTrackPlaylistRel`'s first real subclass, mirroring how `Track`/`Playlist` became kit-owned in `v0.5.0`/`v0.6.0`. `TRACK_PLAYLIST_REL_MODEL` is dropped from `checks.py`'s required-settings validation and from every place the kit read it as a setting (`PlaylistManager.py`, `AbstractTrackManager.py`); the kit now hardcodes its own concrete model instead, same as it now hardcodes `Playlist`.
- `Track.playlists`, a real `PrivateManyToManyField(Playlist, through=TrackPlaylistRel)`. This is now possible because the through model is kit-owned, removing the cross-app migration cycle that forced its removal in `v0.6.0`.
- `tests/fixture_app` re-points its `TrackPlaylistRel` FKs at the kit's new concrete model and drops its own local `TrackPlaylistRel`/`TrackPlaylistRelManager`.

### Changed

- **Breaking:** consuming apps must drop their own `TrackPlaylistRel` model and `TRACK_PLAYLIST_REL_MODEL` setting; playlist-membership rows now live in the kit's own `the_music_tree_genre_kit_track_playlist_rel` table.

## [0.6.1] - 2026-08-22

### Added

- `pytest-cov`/`coverage.py` wired into the dev dependencies and test config (`fail_under = 85`, `show_missing = true`), plus new tests across `tests/test_track_manager.py`, `tests/test_playlist.py`, `tests/test_playlist_manager.py`, `tests/test_criteria_field.py`, `tests/test_descendant_aware_field.py`, and `tests/test_tree_node_serializer.py`, raising total statement coverage from ~78% to ~85%.

### Fixed

- `PlaylistTypesLabel` imported a class named `ManualPlaylistTypeLabel` that doesn't exist in that module (only `VALUE` does), breaking every import chain that touches `PlaylistTypesLabel` since the `v0.6.0` playlist hoist.
- Documented (via a regression test, not a code fix — out of scope for this test-only change) a latent bug in `AbstractTrackManager.delete_instance`: it reads `instance.playlists_with_positions`, an attribute no model or mixin in this stack defines, so the method always raises `AttributeError`. Real deletion logic lives in and works via `delete_instance_with_checking_album_and_artists_potential_deletion`, which callers should use directly until `delete_instance` itself is fixed.

## [0.6.0] - 2026-08-22

### Added

- Concrete `Playlist` model and `PlaylistManager` (`the_music_tree_genre_kit.playlist`), built via Django multi-table inheritance exactly like `Track` in `v0.5.0`, so `grow-the-music-tree-api`'s and `hear-the-music-tree-api`'s near-identical `Playlist`/`ManualPlaylist`/`PlaylistManager` no longer need to be duplicated per app. `ManualPlaylist`/`CriteriaPlaylist` become true MTI children of the kit's `Playlist` in each app, mirroring `YoutubeTrack`/`UploadedTrack`'s relationship to the kit's `Track`.
- `AbstractManualPlaylist` (`the_music_tree_genre_kit.manual_playlist`), a pure mixin (not extending `Playlist`) providing the `_name`/non-empty-name constraint/`name`/`type_label` logic shared by every app's manual playlist, mirroring `AbstractCriteriaPlaylist`'s existing shape.
- `TrackMixin`/`TrackMixinManager`/`TrackMixinWithInternalNameManager` (`the_music_tree_genre_kit.track_mixin`), hoisted so the kit's own `Playlist` (and any app's `Criteria`/`Album`/`Artist`) can share one canonical implementation instead of each app carrying its own copy.
- `AbstractTrackPlaylistRel.playlist`/`.track` now resolve to the kit's own concrete `Playlist`/`Track` directly (`"the_music_tree_genre_kit.Playlist"`/`.Track"`) instead of a per-app `PLAYLIST_MODEL` setting, since a single shared physical table needs no app-specific configuration. `PLAYLIST_MODEL` is dropped from `checks.py`'s required-settings validation.
- `tests/fixture_app` proves the abstraction in-kit: adds `ManualPlaylist`, and re-points `CriteriaPlaylist` as an MTI child of the kit's `Playlist`, alongside the existing `Track`/`Album`/`Artist` fixture coverage.

### Fixed

- Removed `Track.playlists`, the M2M-through field added in `v0.5.0` (`through=settings.TRACK_PLAYLIST_REL_MODEL`). It was purely declarative — never queried anywhere; all playlist-membership logic already goes through `TRACK_PLAYLIST_REL_MODEL` directly — and structurally broke `makemigrations` for any consuming app: `swappable_dependency` requires the through model to live in that app's first migration, but the rel model also FKs the kit's `Track`, which in turn needs that same app's `ARTIST_MODEL`/`ALBUM_MODEL`/`CRITERIA_MODEL` from its first migration, an unresolvable cycle. Confirmed via `tests/fixture_app`, whose squashed initial migration hit exactly this `CircularDependencyError`; fixed there by also splitting the fixture's `Track`/`TrackPlaylistRel` creation into a second migration after the swappable models, mirroring `grow-the-music-tree-api`'s real migration history.

## [0.5.0] - 2026-08-21

### Added

- Shared `Track` model and `AbstractTrackManager` (`the_music_tree_genre_kit.track`), built via Django multi-table inheritance so `grow-the-music-tree-api`'s and `hear-the-music-tree-api`'s near-identical `Track`/`UploadedTrack` managers can subclass a single concrete implementation instead of duplicating genre-playlist add/remove/update and album/artist orphan-cleanup logic. `Track.artists`/`.album`/`.playlists` resolve via new `ARTIST_MODEL`/`ALBUM_MODEL` swappable settings (same mechanism as the existing `CRITERIA_MODEL`/`TRACK_MODEL`/`PLAYLIST_MODEL`), validated by `checks.py`. `AbstractTrackManager.criteria_playlist_model` is a plain class attribute wired by the concrete app's manager module, mirroring the existing `lineage_rel_model`/`track_playlist_rel_model`/`track_model` precedent.
- `tests/fixture_app` proves the abstraction in-kit: its `Track` is now an MTI child of the kit's `Track`, alongside new `Album`/`Artist`/`Playlist`/`CriteriaPlaylist`/`TrackPlaylistRel` fixture models exercising the full manager end-to-end.

## [0.4.0] - 2026-08-21

### Added

- `AbstractCriteriaManager._on_before_delete` is now fully concrete (root-criteria direct-track transfer to the criteria-less playlist, tagged-track genre clearing, child reparenting), built on the sibling `AbstractCriteriaPlaylistManager` reached via `instance.criteria_playlist`. Fixes a latent bug hoisted out of grow-the-music-tree-api: the app-level `_on_before_delete` implementations used a `Genre`-specific FK-leaf relation as "direct tracks", which is always empty for non-leaf-FK criteria types like `Tag`, silently orphaning directly-tagged tracks on root deletion instead of moving them to the criteria-less playlist. `_get_direct_tracks` is now a concrete, overridable default (generic `TrackPlaylistRel`-based; override for criteria types whose leaf FK propagates rows to ancestor playlists, e.g. `Genre`). App-specific side effects (e.g. file-metadata sync) are now a new `_on_track_genre_cleared(track)` hook.
- `AbstractCriteriaPlaylistManager._get_direct_tracks` renamed to the public `get_direct_tracks`, since `AbstractCriteriaManager` now calls it directly.

### Changed

- `tests/fixture_app`'s `Track` model gained a `genre` FK to `Criteria`, to exercise the new concrete `_on_before_delete` in-kit.

## [0.3.0] - 2026-08-21

### Added

- `GenreExampleTreeMixin` for the `tree/load-example` action.
- `AbstractCriteriaViewSet` shared across the `tree/import_tree` actions.
- Shared example genre tree fixture bundled with the package.
- `AbstractCriteriaPlaylist`/`AbstractCriteriaPlaylistManager` and `AbstractTrackPlaylistRel`/`AbstractTrackPlaylistRelManager`, hoisting the near-100%-duplicated `CriteriaPlaylist`/`TrackPlaylistRel` logic out of grow-the-music-tree-api and hear-the-music-tree-api. The manager is fully concrete — no required-override hooks — via `track_playlist_rel_model`/`track_model` class attributes wired by the consuming app, mirroring the existing `AbstractCriteriaManager.lineage_rel_model` pattern. Consuming apps must set `settings.CRITERIA_MODEL`/`settings.TRACK_MODEL`/`settings.PLAYLIST_MODEL`, validated by a new Django system check.
- `bootstrap_criterialess_playlists_for_user()`, an idempotent helper that ensures the criteria-less catch-all `CriteriaPlaylist` rows exist for a user — fixes `CriteriaPlaylist.DoesNotExist` when deleting a root `Genre`/`Tag` in apps that never created these rows.

### Changed

- Bumped the `the-music-tree-api-kit` dependency pin to `v0.2.0`.

## [0.2.2] - 2026-08-12

### Fixed

- Replaced abstract `Meta.model` with factory functions in criteria serializers.

## [0.2.1] - 2026-08-11

### Fixed

- Bumped the `the-music-tree-api-kit` dependency pin from a raw commit SHA to the `v0.1.0` tag — tags give a stable, auditable reference; a raw SHA pin doesn't communicate intent and can't be diffed against a changelog.

## [0.2.0] - 2026-08-11

### Changed

- Depend on `the-music-tree-api-kit` for generic infra instead of duplicating it in-package.

### Fixed

- Moved a logger assignment above the import block in `TreeField`.

## [0.1.0] - 2026-08-10

- Initial release.
