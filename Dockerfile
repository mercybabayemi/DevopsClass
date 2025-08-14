# 1. Use official Python base image
FROM python:3.11-slim

# 2. Set working directory
WORKDIR /app

# 3. Install build tools
RUN apt-get update && apt-get install -y build-essential

# 4. Copy requirements and install
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy all backend code
COPY backend/ .

# 6. Expose Flask port
EXPOSE 5000

# 7. Run application
CMD ["python", "app.py"]
