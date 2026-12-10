# Changelog

## [0.11.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/graph-v0.10.0...graph-v0.11.0) (2026-12-10)


### ⚠ BREAKING CHANGES

* **genre-graph:** derive overview umbrella from members only ([#396](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/396))

### Features

* **genre-graph:** derive overview umbrella from members only ([#396](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/396)) ([99bd2f0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/99bd2f083457f915c616e2f24f432ed91b543484))

## [0.10.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/graph-v0.9.0...graph-v0.10.0) (2026-12-06)


### ⚠ BREAKING CHANGES

* **genre-graph:** contract 7, succession relation between overviews ([#378](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/378))

### Features

* **genre-graph:** contract 7, succession relation between overviews ([#378](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/378)) ([e18b40d](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/e18b40d81d53ca3efd5192589b76fd12ed41fe72))

## [0.9.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/graph-v0.8.0...graph-v0.9.0) (2026-12-03)


### Features

* **genre-graph:** allow curated umbrellas on non-overview genres ([#370](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/370)) ([fa6caee](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/fa6caee753f27c2cc7a3dc00b69a378d5c8b6a81))

## [0.8.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/graph-v0.7.0...graph-v0.8.0) (2026-12-01)


### ⚠ BREAKING CHANGES

* **genre-graph:** contract 6, isOverview replaces kind ([#356](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/356))

### Features

* **genre-graph:** contract 6, isOverview replaces kind ([#356](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/356)) ([e5f626e](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/e5f626e8edfa079a89bd1449389c4a117c4ecab0))

## [0.7.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/graph-v0.6.1...graph-v0.7.0) (2026-11-26)


### ⚠ BREAKING CHANGES

* **genre-graph:** contract 5 with global roots and three relations ([#348](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/348))

### Features

* **genre-graph:** contract 5 with global roots and three relations ([#348](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/348)) ([3721139](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/37211390ff3483b87809dd6d3e20680def471700))

## [0.6.1](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/graph-v0.6.0...graph-v0.6.1) (2026-11-22)


### Bug Fixes

* **graph:** respect regional access in restricted scope ([#329](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/329)) ([52fa2d0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/52fa2d06d37954de58e984c5af60e85eef6a90eb))

## [0.6.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/graph-v0.5.0...graph-v0.6.0) (2026-11-21)


### ⚠ BREAKING CHANGES

* **genre-graph:** allow classification and derivation to coexist ([#327](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/327))

### Bug Fixes

* **genre-graph:** allow classification and derivation to coexist ([#327](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/327)) ([19f2f0a](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/19f2f0a068be609167ceda43aba0337cd5ec966a))

## [0.5.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/graph-v0.4.0...graph-v0.5.0) (2026-11-21)


### ⚠ BREAKING CHANGES

* **genre-graph:** contract 4 with computed restricted/expression classification edges ([#324](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/324))

### Features

* **genre-graph:** contract 4 with computed restricted/expression classification edges ([#324](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/324)) ([4710201](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/4710201b52ed73a2cd1a5d18990eb9bfe2a024c0))

## [0.4.0](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/compare/graph-v0.3.0...graph-v0.4.0) (2026-11-21)


### Features

* **genre-graph:** add derivation relation and contract 3 ([#319](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/issues/319)) ([cfc8f97](https://github.com/BehindTheMusicTree/the-music-tree-genre-kit/commit/cfc8f97110d5e8f600632f36d37df2d7fc2fe3ea))

## [Unreleased]

## [0.3.0] - 2026-11-20

### Breaking

- `boundaries`, `canonicalState` and `isUnacceptedRoot` are removed from the schema; `canonicalRoots` is required. `GenreGraph.canonical_state` returns `canonical` or `regional` for genres. `boundary_results`, `boundary_witness` and `evaluate_boundaries` are gone (`boundaries.py` is now `validation.py`).
- Scopes follow typed access (one expression-to-style jump, then classification only); `normalize_attributions` is order independent and exact.
- A genre expression that shares every region with its regional style is now rejected.

### Added

- `GenreGraph.merged(source, target, provenance)`.

## [0.2.0] - 2026-11-20

### Added

- Expressions of non-canonical styles (`before_entry` and `after_exit`): `expression_style` accepts any genre, and selecting a non-canonical style (or a region) now includes its expressions and their regional population.

### Breaking

- A classified genre (one with a classification parent) can no longer be a regional member; only classification roots can. Use an expression instead.
- The "Expression style must be canonical" validation is removed.

## [0.1.0] - 2026-11-15

### Added

- Pure Python genre graph validation, canonical boundaries, regional memberships,
  scoped expressions, attribution normalization and the bundled graph schema.
