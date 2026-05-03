FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV CATALOG_URL=http://catalog:8001
ENV CART_URL=http://cart:8002
ENV SHIPPING_URL=http://shipping:8003

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
