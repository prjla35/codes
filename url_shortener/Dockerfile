FROM python:3.13-slim
WORKDIR /shortener
COPY  shortener.py redirector.py .
RUN pip install --no-cache-dir redis fastapi uvicorn requests
EXPOSE 8000
CMD [ "uvicorn", "redirector:app", "--host", "0.0.0.0", "--port", "8000" ] 