FROM python:3.13-slim
WORKDIR /api
COPY joke.py .
RUN pip install --no-cache-dir redis fastapi uvicorn requests beautifulsoup4
EXPOSE 8000
CMD [ "uvicorn", "joke:app", "--host", "0.0.0.0", "--port", "8000" ] 