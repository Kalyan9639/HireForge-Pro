# Use a slim Python image for faster deployment and smaller size
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /app

# Install system dependencies required for some python packages
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first to leverage Docker cache
COPY requirements.txt .

# Install python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Pre-download SentenceTransformer and Transformers pipeline models to avoid runtime cold starts
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
RUN python -c "from transformers import pipeline; pipeline('zero-shot-classification', model='sentence-transformers/nli-distilroberta-base-v2')"

# Copy the rest of the application code
COPY . .

# Set default port and expose it
ENV PORT=8080
EXPOSE 8080

# Run the application using uvicorn binding dynamically to PORT env variable
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT}"]
