FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# نسخ كود الـ backend ومجلد الـ frontend
COPY backend/ .
COPY frontend/ /frontend/

EXPOSE 5000

CMD ["python", "app.py"]
