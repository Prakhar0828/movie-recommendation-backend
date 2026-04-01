"""
Movies API endpoints for the movie recommendation system.
Handles movie-related HTTP requests.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.connection import get_database_session
from app.models.movie import MovieResponse, MovieCreate
from app.services.movie_service import MovieService

router = APIRouter(prefix="/api/v1/movies", tags=["movies"])


@router.get("/", response_model=List[MovieResponse])
def get_all_movies(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    db: Session = Depends(get_database_session)
) -> List[MovieResponse]:
    """
    Get all movies with pagination.
    
    Args:
        skip: Number of records to skip for pagination
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of movies
    """
    return MovieService.get_all_movies(db, skip, limit)


@router.get("/{movie_id}", response_model=MovieResponse)
def get_movie_by_id(
    movie_id: int,
    db: Session = Depends(get_database_session)
) -> MovieResponse:
    """
    Get a specific movie by its ID.
    
    Args:
        movie_id: Movie ID
        db: Database session
        
    Returns:
        Movie details
        
    Raises:
        HTTPException: If movie is not found
    """
    movie = MovieService.get_movie_by_id(db, movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@router.post("/", response_model=MovieResponse, status_code=201)
def create_movie(
    movie_data: MovieCreate,
    db: Session = Depends(get_database_session)
) -> MovieResponse:
    """
    Create a new movie.

    Args:
        movie_data: Movie creation data
        db: Database session

    Returns:
        Created movie details
    """
    try:
        return MovieService.create_movie(db, movie_data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to create movie") 