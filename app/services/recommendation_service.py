"""
Recommendation service layer containing business logic for movie recommendations.
Handles recommendation generation and validation.
"""

import logging
from typing import List
from sqlalchemy.orm import Session

from app.database.operations import MovieOperations, GenreOperations
from app.models.movie import RecommendationResponse, GenreSelectionRequest, MovieResponse

logger = logging.getLogger(__name__)


class RecommendationService:
    """Service class for recommendation-related business logic."""
    
    @staticmethod
    def generate_recommendations(db: Session, request: GenreSelectionRequest) -> RecommendationResponse:
        """
        Generate movie recommendations based on selected genres.
        
        Args:
            db: Database session
            request: Genre selection request
            
        Returns:
            Recommendation response with movies
        """
        # Validate genres exist in database
        valid_genres = RecommendationService._validate_genres(db, request.genres)
        
        if not valid_genres:
            raise ValueError("None of the provided genres exist in the database")
        
        # Get random movies from selected genres
        movies = MovieOperations.get_random_movies_by_genres(
            db, valid_genres, request.count
        )
        
        # Convert to response format
        movie_responses = [
            RecommendationService._convert_movie_to_response(movie) 
            for movie in movies
        ]
        
        return RecommendationResponse(
            movies=movie_responses,
            total_count=len(movie_responses),
            selected_genres=valid_genres
        )
    
    @staticmethod
    def get_random_recommendations(db: Session, count: int = 10) -> RecommendationResponse:
        """
        Get completely random movie recommendations.
        
        Args:
            db: Database session
            count: Number of random movies to return
            
        Returns:
            Recommendation response with random movies
        """
        movies = MovieOperations.get_random_movies(db, count)
        
        movie_responses = [
            RecommendationService._convert_movie_to_response(movie) 
            for movie in movies
        ]
        
        return RecommendationResponse(
            movies=movie_responses,
            total_count=len(movie_responses),
            selected_genres=[]
        )
    
    @staticmethod
    def get_available_genres(db: Session) -> List[str]:
        """
        Get all available genres in the database.
        
        Args:
            db: Database session
            
        Returns:
            List of available genre names
        """
        genres = GenreOperations.get_all_genres(db)
        return [genre.name for genre in genres]
    
    @staticmethod
    def _validate_genres(db: Session, genres: List[str]) -> List[str]:
        """
        Validate that the provided genres exist in the database.
        
        Args:
            db: Database session
            genres: List of genre names to validate
            
        Returns:
            List of valid genre names
        """
        valid_genres = []
        for genre_name in genres:
            genre = GenreOperations.get_genre_by_name(db, genre_name)
            if genre:
                valid_genres.append(genre_name)
        
        return valid_genres
    
    @staticmethod
    def _convert_movie_to_response(movie) -> MovieResponse:
        """
        Convert Movie ORM object to MovieResponse.
        
        Args:
            movie: Movie ORM object
            
        Returns:
            MovieResponse object
        """
        return MovieResponse(
            id=movie.id,
            title=movie.title,
            year=movie.year,
            description=movie.description,
            rating=movie.rating,
            poster_url=movie.poster_url,
            genres=[genre.name for genre in (movie.genres or [])],
            created_at=movie.created_at,
            updated_at=movie.updated_at
        ) 