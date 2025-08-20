
# apps/boutique-mcp/Dockerfile
FROM python:3.11-slim
WORKDIR /app
# Optional: HTML parsing; safe to ignore if pip fails
RUN pip install --no-cache-dir beautifulsoup4 lxml || true
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
EXPOSE 8080
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
