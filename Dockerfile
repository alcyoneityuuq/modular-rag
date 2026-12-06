FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu \
    && pip install --no-cache-dir -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple --extra-index-url https://pypi.org/simple

COPY . .

RUN mkdir -p /app/db /app/document /app/log

EXPOSE 8002

ENV PYTHONPATH=/app
CMD ["python", "web/http_service.py"]