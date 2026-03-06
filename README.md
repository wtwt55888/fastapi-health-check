# FastAPI Health Check Service

A simple FastAPI application with health check endpoints.

## Features
- FastAPI-based health check service
- Standard health response format
- Multiple health check endpoints
- Logging support

## API Endpoints
- GET `/` - Root endpoint with basic application info
- GET `/health` - Health check endpoint indicating service operational status
- GET `/ready` - Readiness check endpoint indicating service is ready to serve traffic

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python main.py
```

3. Visit http://localhost:8000/health to check the health status.

## Usage Examples

### Health Check
```bash
curl http://localhost:8000/health
```
Response:
```json
{
  "status": "healthy",
  "service": "fastapi-health-check",
  "version": "1.0.0"
}
```

### Readiness Check
```bash
curl http://localhost:8000/ready
```
Response:
```json
{
  "status": "ready",
  "service": "fastapi-health-check",
  "version": "1.0.0"
}
```
