# syntax=docker/dockerfile:1

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8080

WORKDIR /app

# Install runtime deps (if you need OS packages, add here)
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install Python deps first (better layer caching)
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy source
COPY . .

# Run as non-root
USER 65532:65532

EXPOSE 8080

# Use shell form so $PORT is expanded at runtime (required on Cloud Run)
CMD exec gunicorn --bind :$PORT --workers 2 --threads 8 --timeout 0 app.main:app


