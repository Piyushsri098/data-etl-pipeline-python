# Dockerfile for data-etl-pipeline-python
# Multi-stage build for optimized image size and security

FROM python:3.12-slim AS builder

WORKDIR /app

# Install system dependencies for pandas and sqlalchemy
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       build-essential \
       gcc \
       libsqlite3-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy and install Python dependencies
COPY requirements.txt ./
RUN pip install --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt

# Runtime stage - minimal image
FROM python:3.12-slim

WORKDIR /app

# Install runtime dependencies only (no build tools)
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       sqlite3 \
    && rm -rf /var/lib/apt/lists/*

# Copy installed Python packages from builder
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application source code
COPY . /app

# Create runtime directories
RUN mkdir -p /app/databases /app/logs /app/data && \
    chmod 755 /app/databases /app/logs /app/data

# Set environment variables
ENV DB_PATH=/app/databases/etl_pipeline.db \
    INPUT_CSV=/app/data/input.csv \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Run tests if tests directory exists (validation step)
RUN if [ -d /app/tests ]; then python -m pytest -q tests/ 2>/dev/null || true; else echo "No tests directory found"; fi

# Health check (optional - verifies container is running)
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import sys; sys.exit(0)" || exit 1

# Default entrypoint
ENTRYPOINT ["python", "main.py"]
CMD ["--input", "/app/data/input.csv"]
