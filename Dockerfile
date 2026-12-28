FROM python:3.15-slim@sha256:0f67aa500f18586fe4e9bb124c4431661e28e5254fddab76027fc8b8fc751b8a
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
