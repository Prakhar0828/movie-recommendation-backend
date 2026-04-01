"""
Movie service layer containing business logic for movie operations.
Handles movie-related operations and data transformation.
"""

import logging
from typing import List, Optional
from sqlalchemy.orm import Session

from app.database.operations import MovieOperations, GenreOperations, MovieGenreOperations
from app.models.movie import Movie, MovieResponse, MovieCreate

logger = logging.getLogger(__name__)


class MovieService:
    """Service class for movie-related business logic."""
    
    @staticmethod
    def get_all_movies(db: Session, skip: int = 0, limit: int = 100) -> List[MovieResponse]:
        """
        Get all movies with pagination.
        
        Args:
            db: Database session
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of movie responses
        """
        movies = MovieOperations.get_all_movies(db, skip, limit)
        return [MovieService._convert_to_response(movie) for movie in movies]
    
    @staticmethod
    def get_movie_by_id(db: Session, movie_id: int) -> Optional[MovieResponse]:
        """
        Get a movie by its ID.
        
        Args:
            db: Database session
            movie_id: Movie ID
            
        Returns:
            Movie response or None if not found
        """
        movie = MovieOperations.get_movie_by_id(db, movie_id)
        if movie:
            return MovieService._convert_to_response(movie)
        return None
    
    @staticmethod
    def get_movies_by_genres(db: Session, genres: List[str]) -> List[MovieResponse]:
        """
        Get movies that belong to any of the specified genres.
        
        Args:
            db: Database session
            genres: List of genre names
            
        Returns:
            List of movie responses
        """
        movies = MovieOperations.get_movies_by_genres(db, genres)
        return [MovieService._convert_to_response(movie) for movie in movies]
    
    @staticmethod
    def get_random_movies(db: Session, count: int = 10) -> List[MovieResponse]:
        """
        Get random movies from the database.
        
        Args:
            db: Database session
            count: Number of random movies to return
            
        Returns:
            List of random movie responses
        """
        movies = MovieOperations.get_random_movies(db, count)
        return [MovieService._convert_to_response(movie) for movie in movies]
    
    @staticmethod
    def create_movie(db: Session, movie_data: MovieCreate) -> MovieResponse:
        """
        Create a new movie with genres.
        
        Args:
            db: Database session
            movie_data: Movie creation data
            
        Returns:
            Created movie response
        """
        # Extract genres from movie data
        genres = movie_data.genres
        movie_dict = movie_data.dict()
        del movie_dict['genres']

        # Create movie
        movie = MovieOperations.create_movie(db, movie_dict)

        # Add genres to movie
        try:
            MovieGenreOperations.add_genres_to_movie(db, movie.id, genres)
        except Exception:
            logger.exception("Failed to add genres to movie %d, rolling back", movie.id)
            db.delete(movie)
            db.commit()
            raise ValueError(f"Failed to add genres {genres} to movie")

        # Refresh movie to get updated genre relationships
        db.refresh(movie)

        return MovieService._convert_to_response(movie)
    
    @staticmethod
    def _convert_to_response(movie: Movie) -> MovieResponse:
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