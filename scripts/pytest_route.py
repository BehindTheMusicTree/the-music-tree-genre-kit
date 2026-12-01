"""Route a PR to the full test jobs or to a skip (#339, BehindTheMusicTree/github-config#85).

Reads `git diff --no-renames -z --name-status` on stdin (a rename lists its old path as a deletion and its new path
as an addition) and prints `mode=skip` or `mode=full`. Skip only when every path is explicitly known to have no effect
on `pytest-sqlite`, `pytest-postgres` and `coverage`; anything unknown, an empty input or a mixed diff runs in full.
Stdlib only: runs on the runner's system python.
Add a path here only after checking that `tests/`, `pyproject.toml`, `packages/genre-graph/pyproject.toml` and what
they import do not read it.
"""

import sys

SKIP_SUFFIXES = (".md",)
SKIP_FILES = frozenset(
    {
        "LICENSE",
        "packages/genre-graph/LICENSE",
        ".release-please-manifest.json",
        "release-please-config.json",
        ".github/release-policy.json",
        ".github/genre-graph-release-policy.json",
        ".github/workflows/agent-drift.yml",
        ".github/workflows/org-conformance.yml",
        ".github/workflows/pr-title.yml",
        ".github/workflows/release.yml",
    }
)
SKIP_PREFIXES = (".agents/", ".claude/", ".github/skills/")
# `readme` and `license` in the pyproject files: deleting (or renaming away) these breaks `uv sync`.
BUILD_INPUTS = frozenset({"README.md", "packages/genre-graph/README.md", "LICENSE", "packages/genre-graph/LICENSE"})


def is_skippable(status: str, path: str) -> bool:
    if status.startswith("D") and path in BUILD_INPUTS:
        return False
    return path in SKIP_FILES or path.endswith(SKIP_SUFFIXES) or path.startswith(SKIP_PREFIXES)


def classify(entries: list[tuple[str, str]]) -> tuple[str, list[str]]:
    """Return ("skip" | "full", the paths that forced a full run)."""
    if not entries:
        return "full", []
    offending = [p for s, p in entries if not is_skippable(s, p)]
    return ("full" if offending else "skip"), offending


def parse(raw: bytes) -> list[tuple[str, str]] | None:
    """Parse NUL-separated status/path pairs; None when the stream is malformed."""
    tokens = [t for t in raw.decode("utf-8", "surrogateescape").split("\0")]
    if tokens and tokens[-1] == "":
        tokens.pop()
    if len(tokens) % 2:
        return None
    return [(tokens[i], tokens[i + 1]) for i in range(0, len(tokens), 2)]


def main() -> None:
    entries = parse(sys.stdin.buffer.read())
    if entries is None:
        print("pytest_route: full run (malformed diff)", file=sys.stderr)
        print("mode=full")
        return
    mode, offending = classify(entries)
    if mode == "full":
        print(f"pytest_route: full run ({'; '.join(offending[:5]) or 'no changed files reported'})", file=sys.stderr)
    print(f"mode={mode}")


if __name__ == "__main__":
    main()
