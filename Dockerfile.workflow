FROM python:3.12-slim

WORKDIR /app

# Install trusted CA certificates
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

    
# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy workflow application source
COPY src/ ./src/

# Make loan_workflow package available
ENV PYTHONPATH=/app/src

EXPOSE 8001

CMD ["uvicorn", "loan_workflow.api.main:app", "--host", "0.0.0.0", "--port", "8000"]