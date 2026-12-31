
# Base Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy application files
COPY app.py .

# Run application
CMD ["python", "app.py"]
