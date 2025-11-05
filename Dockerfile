
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY backend/ /app/

RUN pip install --no-cache-dir websockets

EXPOSE 8765

CMD ["python", "main.py"]
