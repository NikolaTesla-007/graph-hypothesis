# Contributing to graph-hypothesis

Contributions are welcome, whether a bug report, a feature request, documentation,
or code.

## Reporting issues

Open an issue on the GitHub repository describing the problem, the version you are
using, and a minimal example that reproduces it.

## Development setup

1. Fork and clone the repository.
2. Create and activate a virtual environment.
3. Install the package in editable mode with the development extras:

   ```bash
   pip install -e ".[dev]"
   ```

## Running the tests

The test suite uses `pytest`:

```bash
pytest
```

To check coverage:

```bash
pytest --cov=graph_hypothesis
```

## Coding guidelines

- Keep public functions documented with docstrings describing arguments,
  return values, and raised exceptions.
- Add or update tests for any behavior you change. New metrics or statistical
  changes must include tests that pin down the expected numerical behavior.
- Statistical methods should cite their source in the docstring where relevant.

## Submitting changes

1. Create a branch for your change.
2. Make your change with accompanying tests and a `CHANGELOG.md` entry.
3. Open a pull request describing what you changed and why.

## Disclosure of AI assistance

If you used AI tools to help author a contribution, please note this in your
pull request. The human author is responsible for reviewing and validating all
submitted code.
