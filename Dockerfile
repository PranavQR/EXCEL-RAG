
FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install UV
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy dependency configuration
COPY pyproject.toml uv.lock README.md ./

# Install dependencies without installing the project yet
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

RUN uv sync --frozen --no-dev --no-install-project

# Hugging Face model cache
ENV HF_HOME=/app/.cache/huggingface

# Download the embedding model using installed Python directly
# This avoids UV trying to build the project before source is copied
RUN .venv/bin/python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')"

# Copy FastAPI application
COPY app/ ./app/

# IMPORTANT: Preserve the src directory
COPY src/ ./src/

# Copy application data
COPY data/ ./data/

# Install the actual Python project
RUN uv sync --frozen --no-dev

# Activate virtual environment
ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

# Start FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

























# FROM python:3.12-slim

# WORKDIR /app

# # Install uv
# RUN pip install --no-cache-dir uv

# # Copy project files
# COPY . .

# # Install dependencies using uv and the lockfile
# RUN uv sync --frozen --no-dev

# # Use the virtual environment created by uv
# ENV PATH="/app/.venv/bin:$PATH"
# ENV PYTHONPATH="/app"

# EXPOSE 8000

# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
