FROM python:3.15-slim@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d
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
