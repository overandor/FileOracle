FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy backend requirements and install
COPY backend/requirements.txt /app/backend/requirements.txt
RUN pip install --no-cache-dir -r /app/backend/requirements.txt

# Copy application files
COPY backend /app/backend
COPY frontend /app/frontend

# Expose port 7860 for Hugging Face Spaces (default) or 8000
EXPOSE 7860

# Run FastAPI app serving frontend static files or direct API
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "7860"]
