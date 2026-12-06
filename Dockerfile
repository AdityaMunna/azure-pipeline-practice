FROM python:3.14-slim

WORKDIR /app

COPY system_info.py /app

CMD ["python3", "system_info.py"]