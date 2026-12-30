FROM python:3.11-slim

RUN pip install --no-cache-dir fastmcp

COPY server.py /app/server.py
WORKDIR /app

EXPOSE 10000

CMD ["python", "server.py"]
