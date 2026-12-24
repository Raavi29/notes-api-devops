# Multi-stage-ish, small image for the Flask notes API.
FROM python:3.12-slim

# Don't write .pyc files; flush logs immediately (good for container logs).
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app

# Install deps first so this layer is cached when only code changes.
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

EXPOSE 5000

# Run with gunicorn (a real WSGI server) in production, not Flask's dev server.
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:create_app()"]
