# ---- Build stage ----
FROM python:3.12-slim AS builder

WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ---- Runtime stage ----
FROM python:3.12-slim

RUN groupadd -r myuser && useradd -r -g myuser myuser

WORKDIR /app
COPY --from=builder /install /usr/local
COPY --chown=myuser:myuser . .

USER myuser

EXPOSE 5004

CMD ["gunicorn", "--bind", "0.0.0.0:5004", "--access-logfile", "-", "--error-logfile", "-", "app:create_app()"]