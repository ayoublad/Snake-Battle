FROM python:3.14-slim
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
