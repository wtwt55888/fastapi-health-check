from fastapi import FastAPI
import asyncio
import logging

app = FastAPI()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.get("/")
async def read_root():
    return {"message": "FastAPI Health Check Application"}


@app.get("/health")
async def health_check():
    """
    Health check endpoint that confirms the service is operational
    """
    # In a real app, you might check database connections, external services, etc.
    # For this basic implementation, we'll just return a healthy status
    
    logger.info("Health check endpoint accessed")
    
    return {
        "status": "healthy",
        "service": "fastapi-health-check",
        "version": "1.0.0"
    }


@app.get("/ready")
async def readiness_check():
    """
    Readiness check endpoint that confirms the service is ready to serve traffic
    """
    logger.info("Readiness check endpoint accessed")
    
    # This would typically check if all dependencies are ready
    # For this basic implementation, we'll just return a ready status
    return {
        "status": "ready",
        "service": "fastapi-health-check",
        "version": "1.0.0"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)