"""
Recommendations API endpoints for the movie recommendation system.
Handles recommendation-related HTTP requests.
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.connection import get_database_session
from app.models.movie import RecommendationResponse, GenreSelectionRequest
from app.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/api/v1/recommendations", tags=["recommendations"])


@router.post("/", response_model=RecommendationResponse)
def get_recommendations(
    request: GenreSelectionRequest,
    db: Session = Depends(get_database_session)
) -> RecommendationResponse:
    """
    Get movie recommendations based on selected genres.
    
    Args:
        request: Genre selection request
        db: Database session
        
    Returns:
        Movie recommendations
        
    Raises:
        HTTPException: If no valid genres are provided
    """
    try:
        return RecommendationService.generate_recommendations(db, request)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/random", response_model=RecommendationResponse)
def get_random_recommendations(
    count: int = Query(10, ge=1, le=50, description="Number of random movies to return"),
    db: Session = Depends(get_database_session)
) -> RecommendationResponse:
    """
    Get completely random movie recommendations.
    
    Args:
        count: Number of random movies to return
        db: Database session
        
    Returns:
        Random movie recommendations
    """
    return RecommendationService.get_random_recommendations(db, count)


@router.get("/genres", response_model=List[str])
def get_available_genres(
    db: Session = Depends(get_database_session)
) -> List[str]:
    """
    Get all available genres in the database.
    
    Args:
        db: Database session
        
    Returns:
        List of available genre names
    """
    return RecommendationService.get_available_genres(db) 