# Start with a lightweight Python base image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy requirements first to leverage Docker caching
COPY requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application files (app.py and Overview.csv)
COPY . .

# Expose the port
EXPOSE 8000

# Run with Gunicorn
# Configured with 1 worker and 4 threads to prevent "Out of Memory" errors
CMD ["gunicorn", "--workers", "1", "--threads", "4", "--bind", "0.0.0.0:8000", "app:app"]