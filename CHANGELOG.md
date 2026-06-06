# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.2] - 2026-06-06

### Changed
- Two-sided permutation p-value now uses the standard "double the smaller tail"
  estimator, `min(1.0, 2 * min(p_greater, p_less))`, replacing the previous
  distance-from-the-mean rule. The new method does not assume a symmetric null
  distribution and is consistent with the one-sided p-values. This changes
  two-sided p-values relative to 0.1.1.
- Documented the two-sided method in the README and corrected the documented
  default of `test_type` to `"two-sided"` (matching the code).
- Added an SPDX `license` field, `license-files`, and `[project.urls]` to the
  packaging metadata so PyPI records the license and links back to the source.

### Fixed
- Corrected the README usage example import from the invalid
  `from graph-hypothesis import ...` to `from graph_hypothesis import ...`.

### Removed
- Moved the ad-hoc `__main__` test block out of the shipped
  `validate_graph` module into the test suite (`tests/test_validate_graph.py`).

## [0.1.1] - 2026-06-03

### Added
- Initial public release: permutation testing on undirected, unweighted,
  node-typed graphs with four metrics (`shortest_path`, `interactions`,
  `axb_motifs`, `interaction_proportion`), multiprocessing, and one- and
  two-sided p-values.
