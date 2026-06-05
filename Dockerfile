# ---------- Builder ----------
FROM python:3.11-slim AS builder

WORKDIR /app

RUN pip install --upgrade pip build

COPY pyproject.toml .
COPY src/ src/

RUN python -m build

# ---------- Runtime ----------
FROM python:3.11-slim

WORKDIR /app

COPY --from=builder /app/dist/*.whl .

RUN pip install --no-cache-dir *.whl

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]