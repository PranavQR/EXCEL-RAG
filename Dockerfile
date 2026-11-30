
# FROM python:3.12-slim

# WORKDIR /app

# # Make the src package accessible
# ENV PYTHONPATH=/app/src

# # Install dependencies
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# # Copy project files
# COPY . .

# # Streamlit port
# EXPOSE 8501

# # Start Streamlit
# CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501"]









# FROM python:3.12-slim

# WORKDIR /app

# # Make project packages accessible
# ENV PYTHONPATH=/app

# # Install dependencies
# COPY requirements.txt .

# RUN pip install --no-cache-dir -r requirements.txt

# # Copy project files
# COPY . .

# # FastAPI port
# EXPOSE 8000

# # Start FastAPI using Uvicorn
# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]




FROM python:3.12-slim

WORKDIR /app

# Install uv
RUN pip install --no-cache-dir uv

# Copy project files
COPY . .

# Install dependencies using uv and the lockfile
RUN uv sync --frozen --no-dev

# Use the virtual environment created by uv
ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONPATH="/app"

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
