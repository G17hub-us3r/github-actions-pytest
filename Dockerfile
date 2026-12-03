# Use the official lightweight Python 3.14 Alpine image to minimize container size.
FROM python:3.14-alpine

# Set the working directory inside the container.
WORKDIR /app

# Copy requirements first to take advantage of Docker layer caching.
COPY requirements.txt .

# Install Python dependencies without storing pip cache to keep the image small.
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application module into the container.
COPY calculator.py .

# Run the application module when the container starts.
CMD ["python", "calculator.py"]
