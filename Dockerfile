FROM python:3.12-slim

# Agar output Python langsung tampil di log & tidak membuat file .pyc
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependency dulu agar layer ini di-cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Salin source code
COPY . .

EXPOSE 5000

# Jalankan dengan gunicorn (server produksi)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
