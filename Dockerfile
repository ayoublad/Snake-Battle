FROM python:3.14-slim@sha-256@sha256:03d49e06b761277805c529646a538515c22d7b1e2240fc62b704b0e027a2ae2e
WORKDIR /app
COPY requirements-server.txt .
RUN pip install --no-cache-dir -r requirements-server.txt
COPY server.py .
COPY game/ game/
ENV HOST=0.0.0.0
ENV PORT=8765
ENV PYTHONUNBUFFERED=1
EXPOSE 8765
CMD ["python", "server.py"]
