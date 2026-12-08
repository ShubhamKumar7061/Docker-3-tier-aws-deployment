# Lightweight Python base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Python environment settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy backend application
COPY . .

# Backend port
EXPOSE 5000

# Start Flask application
CMD ["python", "app.py"]
