# GitHub Actions + pytest + GHCR Practice

A minimal Python calculator module and automated `pytest` suite with a GitHub Actions CI/CD pipeline that tests, builds, smoke-tests, and publishes a Docker image to GitHub Container Registry (GHCR).

## Project Structure

- `calculator.py`: Core arithmetic operations (`add`, `subtract`, `multiply`, `divide`), zero-division validation, and a `main()` smoke-check entrypoint.
- `test_calculator.py`: Unit tests covering normal operations, edge cases, and zero-division error handling.
- `requirements.txt`: Pinned test runner dependency (`pytest==9.2.0`).
- `Dockerfile`: Lightweight `python:3.14-alpine` container image definition with OCI repository labels.
- `.dockerignore`: Excludes local caches, virtual environments, and Git metadata from the Docker build context.
- `.github/workflows/ci.yml`: GitHub Actions CI/CD pipeline that runs `pytest -v`, builds and smoke-tests the container image, and publishes to GHCR on `main` pushes.
- `.gitignore`: Excludes Python bytecode caches (`__pycache__/`), virtual environments, and editor/OS metadata files.

## Local Setup and Testing

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## Docker Usage

Build and run the container locally:

```bash
docker build -t github-actions-pytest:1.0.0 .
docker run --rm github-actions-pytest:1.0.0
```

Pull and run the published image from GitHub Container Registry:

```bash
docker pull ghcr.io/g17hub-us3r/github-actions-pytest:1.0.0
docker run --rm ghcr.io/g17hub-us3r/github-actions-pytest:1.0.0
```

## CI/CD Pipeline

The workflow in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on `ubuntu-latest` with `contents: read` and `packages: write` permissions:

1. Checks out the repository with `actions/checkout@v7`.
2. Configures Python `3.14` with `pip` caching via `actions/setup-python@v7`.
3. Installs dependencies from `requirements.txt`.
4. Runs `pytest -v` to verify all unit tests pass before packaging.
5. Builds and smoke-tests the `python:3.14-alpine` Docker image.
6. Authenticates to `ghcr.io` using the scoped `GITHUB_TOKEN` and pushes `1.0.0` and `latest` tags on pushes to `main`.
