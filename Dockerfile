FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for Chroma
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency list and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy everything (src/, .env, vectorstore/, etc.)
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Default command: run app.py from src/
CMD ["streamlit", "run", "src/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
