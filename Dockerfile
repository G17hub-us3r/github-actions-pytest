# Use the official lightweight Python 3.14 Alpine image to minimize container footprint.
FROM python:3.14-alpine

# Link the GHCR package to the source repository for traceability.
LABEL org.opencontainers.image.source="https://github.com/G17hub-us3r/github-actions-pytest"
LABEL org.opencontainers.image.description="Python calculator module verified with pytest and GitHub Actions"

# Set the working directory inside the container.
WORKDIR /app

# Install dependencies before copying application code to preserve Docker build cache.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the calculator module into the image.
COPY calculator.py .

# Execute the calculator smoke-check entrypoint when the container starts.
CMD ["python", "calculator.py"]
