import pytest

from scripts.pytest_route import classify, parse


def entries(*pairs):
    return list(pairs)


@pytest.mark.parametrize(
    "diff",
    [
        [("M", "README.md")],
        [("M", "CHANGELOG.md"), ("M", "LICENSE")],
        [("A", "docs/genre-graph-v2.md"), ("M", ".agents/rules/model-migrations.md")],
        [("M", ".github/skills/code-review/SKILL.md"), ("M", ".github/release-policy.json")],
        [("D", "docs/old.md"), ("A", "docs/new.md")],
    ],
)
def test_documentation_only_skips(diff):
    assert classify(diff) == ("skip", [])


@pytest.mark.parametrize(
    "diff",
    [
        [],
        [("M", "src/the_music_tree_genre_kit/checks.py")],
        [("M", "tests/test_pytest_route.py")],
        [("M", "pyproject.toml")],
        [("M", "uv.lock")],
        [("M", ".github/workflows/validate.yml")],
        [("M", "scripts/pytest_route.py")],
        [("M", "README.md"), ("M", "pyproject.toml")],
        [("D", "README.md")],
        [("D", "packages/genre-graph/README.md")],
        [("D", "LICENSE")],
        [("D", "src/x.py"), ("A", "docs/x.md")],
    ],
)
def test_anything_else_runs_full(diff):
    assert classify(diff)[0] == "full"


def test_parse_pairs_and_rename():
    assert parse(b"D\0old.md\0A\0new.md\0") == [("D", "old.md"), ("A", "new.md")]


def test_parse_malformed_is_none():
    assert parse(b"M\0") is None
