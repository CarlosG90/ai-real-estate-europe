## Dockerfile for AI Real Estate Europe

# Start from a slim Python base image
FROM python:3.11-slim AS base

# Set work directory inside the image
WORKDIR /app

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency list and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY ./app ./app

# Expose the port on which the service will run
EXPOSE 8080

# Define the command to run the API using uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]