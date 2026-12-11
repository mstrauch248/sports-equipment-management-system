FROM python:3.14

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY backend /app/backend

CMD ["python", "-m", "backend.app"]