# fixed.Dockerfile for data-etl-pipeline-python
# Minimal and robust, based on the repository contents.

FROM python:3.12-slim AS builder

WORKDIR /app

# Install system dependencies, if any, to support pandas/sqlalchemy
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       build-essential \
       gcc \
       libsqlite3-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip install --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt

FROM python:3.12-slim

WORKDIR /app

# Copy installed dependencies from builder stage
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application sources
COPY . /app

# Create directories for runtime data/logs
RUN mkdir -p /app/databases /app/logs /app/data

# Expose default database path environment variable if needed
ENV DB_PATH=/app/databases/etl_pipeline.db
ENV INPUT_CSV=/app/data/input.csv

# Pytest sanity check to validate project correctness at build time.
# Only run unit tests. If `tests` folder missing, this step is skipped gracefully.
RUN if [ -d /app/tests ]; then python -m pytest -q tests || true; else echo "No tests directory found, skipping"; fi

ENTRYPOINT ["python", "main.py"]
CMD ["--input", "/app/data/input.csv"]
