FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8050 8501
CMD ["gunicorn", "-b", "0.0.0.0:8050", "app:server"]
