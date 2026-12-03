# GitHub Actions + pytest Practice

A minimal Python calculator module and automated `pytest` test suite configured with GitHub Actions Continuous Integration (CI).

## Project Structure

- `calculator.py`: Core arithmetic operations (`add`, `subtract`, `multiply`, `divide`) with type hints, docstrings, and zero-division validation.
- `test_calculator.py`: Unit tests covering normal operations, edge cases, and zero-division error handling.
- `requirements.txt`: Pinned test runner dependency (`pytest==9.2.0`).
- `.github/workflows/ci.yml`: GitHub Actions workflow that runs `pytest -v` on every `push` and `pull_request` to `main`.
- `.gitignore`: Excludes Python bytecode caches (`__pycache__/`), virtual environments, and editor/OS metadata files.

## Local Setup and Testing

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## CI/CD Workflow

The workflow in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) executes on `ubuntu-latest` with read-only `contents: read` permissions:

1. Checks out the repository with `actions/checkout@v7`.
2. Configures Python `3.14` with `pip` caching via `actions/setup-python@v7`.
3. Installs dependencies from `requirements.txt`.
4. Runs `pytest -v` to validate all test cases before code is merged or released.
