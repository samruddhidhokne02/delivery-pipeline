# Use official lightweight Python image
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Create a non-root user
RUN useradd --create-home --uid 10001 appuser

# Copy project files
COPY app.py .
COPY data/ ./data/
COPY validation/ ./validation/

# Set ownership for application files
RUN chown -R appuser:appuser /app

# Configure environment variable
ENV INPUT_FILE=/app/data/working-data.csv

# Switch to non-root user
USER appuser

# Run the application
CMD ["python", "app.py"]