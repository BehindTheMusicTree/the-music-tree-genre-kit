"""Check the graph version satisfies the kit dependency range.

uv does not compare a workspace member's version with the specifier declared by its dependents,
so a graph bump can leave the range silently. Needs `packaging` (a dev dependency).
"""

import sys
import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

root = tomllib.load(open("pyproject.toml", "rb"))
graph = tomllib.load(open("packages/genre-graph/pyproject.toml", "rb"))["project"]
reqs = [Requirement(d) for d in root["project"]["dependencies"]]
req = next(r for r in reqs if r.name == graph["name"])
if not req.specifier.contains(graph["version"], prereleases=True):
    sys.exit(f"graph {graph['version']} is outside the kit range '{req.specifier}'")
# The graph release PR rewrites every version on this line (release-please generic extra-file), which only yields a
# valid range for a single compatible-release specifier on an X.Y.Z version (the updater only matches three components).
specs = list(req.specifier)
if len(specs) != 1 or specs[0].operator != "~=" or len(Version(specs[0].version).release) != 3:
    sys.exit(f"the kit's graph requirement must be a single '~=X.Y.Z' specifier, got '{req.specifier}'")
lines = [line for line in open("pyproject.toml") if f'"{graph["name"]}' in line]
if len(lines) != 1 or "x-release-please-version" not in lines[0]:
    sys.exit("the kit's graph requirement line must carry the x-release-please-version annotation")
print(f"graph {graph['version']} satisfies '{req.specifier}'")
