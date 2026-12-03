FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Dipendenze di sistema per psycopg2 / build
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc libpq-dev curl \
    && rm -rf /var/lib/apt/lists/*

# Utente non privilegiato con cui gira l'applicazione (il container non gira come root).
RUN useradd --create-home --shell /usr/sbin/nologin appuser

COPY requirements.txt .
# --only-binary: si installano solo wheel già compilate, senza eseguire script setup.py.
RUN pip install --no-cache-dir --only-binary :all: -r requirements.txt

COPY app ./app

USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
