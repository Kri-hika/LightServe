# deploy/Dockerfile
# Multi-stage build: Go server + Python core

# --- Stage 1: Build Go server ---
FROM golang:1.22-alpine AS go-builder
WORKDIR /app/serving
COPY serving/ .
COPY go.mod ../
RUN go build -o /lightserve-server .

# --- Stage 2: Python runtime ---
FROM python:3.11-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY core/ ./core/
COPY cache/ ./cache/
COPY --from=go-builder /lightserve-server /usr/local/bin/lightserve-server

EXPOSE 8080

CMD ["lightserve-server"]
