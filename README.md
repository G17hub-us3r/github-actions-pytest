# GitHub Actions + pytest + GHCR Practice

A minimal Python calculator module and automated `pytest` suite with a GitHub Actions CI/CD workflow that tests the code, builds a Docker image, and publishes it to GitHub Container Registry (GHCR).

## Project Structure

- `calculator.py`: Core arithmetic operations (`add`, `subtract`, `multiply`, `divide`) with type hints, docstrings, and zero-division validation.
- `test_calculator.py`: Unit tests covering arithmetic operations and zero-division error handling.
- `requirements.txt`: Pinned test runner dependency (`pytest==9.2.0`).
- `Dockerfile`: Lightweight `python:3.14-alpine` container image definition.
- `.dockerignore`: Excludes local caches, virtual environments, and Git metadata from the Docker build context.
- `.github/workflows/ci.yml`: GitHub Actions workflow that runs `pytest -v`, builds the Docker image, and pushes `:1.0.0` to GHCR on pushes to `main`.
- `.gitignore`: Excludes Python bytecode caches (`__pycache__/`), virtual environments, and editor/OS metadata files.

## Local Setup and Testing

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## Docker Usage

Build locally:

```bash
docker build -t github-actions-pytest:1.0.0 .
```

Pull the published image from GitHub Container Registry:

```bash
docker pull ghcr.io/g17hub-us3r/github-actions-pytest:1.0.0
```

## CI/CD Workflow

On every `push` to `main`, [`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on `ubuntu-latest` with `contents: read` and `packages: write` permissions:

1. Checks out the repository (`actions/checkout@v7`).
2. Sets up Python `3.14` (`actions/setup-python@v7`).
3. Installs dependencies from `requirements.txt`.
4. Runs `pytest -v`.
5. Builds `ghcr.io/g17hub-us3r/github-actions-pytest:1.0.0`.
6. Logs in to `ghcr.io` using `GITHUB_TOKEN` and pushes the image.
