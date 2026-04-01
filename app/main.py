"""
Main FastAPI application for the movie recommendation system.
Entry point for the backend API.
"""

import logging
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

from app.database.connection import init_database
from app.api import movies, recommendations

# Create FastAPI application
app = FastAPI(
    title="Movie Recommendation System",
    description="A simple movie recommendation system with genre-based filtering",
    version="1.0.0"
)

# Add CORS middleware for frontend integration
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type", "Authorization"],
)

# Include API routers
app.include_router(movies.router)
app.include_router(recommendations.router)


@app.on_event("startup")
async def startup_event():
    """
    Initialize database on application startup.
    """
    init_database()


@app.get("/")
async def root():
    """
    Root endpoint with API information.
    
    Returns:
        API information
    """
    return {
        "message": "Movie Recommendation System API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        Health status
    """
    return {"status": "healthy"} 