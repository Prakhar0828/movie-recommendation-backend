"""
Database CRUD operations for movies and genres.
Handles all database interactions for the movie recommendation system.
"""

import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from sqlalchemy.exc import IntegrityError

from app.models.movie import Movie, Genre, MovieGenre

logger = logging.getLogger(__name__)


class MovieOperations:
    """Database operations for movies."""
    
    @staticmethod
    def get_all_movies(db: Session, skip: int = 0, limit: int = 100) -> List[Movie]:
        """
        Get all movies with pagination.
        
        Args:
            db: Database session
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of movies
        """
        return db.query(Movie).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_movie_by_id(db: Session, movie_id: int) -> Optional[Movie]:
        """
        Get a movie by its ID.
        
        Args:
            db: Database session
            movie_id: Movie ID
            
        Returns:
            Movie object or None if not found
        """
        return db.query(Movie).filter(Movie.id == movie_id).first()
    
    @staticmethod
    def get_movies_by_genres(db: Session, genres: List[str]) -> List[Movie]:
        """
        Get movies that belong to any of the specified genres.
        
        Args:
            db: Database session
            genres: List of genre names
            
        Returns:
            List of movies matching the genres
        """
        return db.query(Movie).join(Movie.genres).filter(
            Genre.name.in_(genres)
        ).distinct().all()
    
    @staticmethod
    def get_random_movies(db: Session, count: int = 10) -> List[Movie]:
        """
        Get random movies from the database.
        
        Args:
            db: Database session
            count: Number of random movies to return
            
        Returns:
            List of random movies
        """
        return db.query(Movie).order_by(func.random()).limit(count).all()
    
    @staticmethod
    def get_random_movies_by_genres(db: Session, genres: List[str], count: int = 10) -> List[Movie]:
        """
        Get random movies from specified genres.
        
        Args:
            db: Database session
            genres: List of genre names
            count: Number of random movies to return
            
        Returns:
            List of random movies from specified genres
        """
        return db.query(Movie).join(Movie.genres).filter(
            Genre.name.in_(genres)
        ).distinct().order_by(func.random()).limit(count).all()
    
    @staticmethod
    def create_movie(db: Session, movie_data: dict) -> Movie:
        """
        Create a new movie.
        
        Args:
            db: Database session
            movie_data: Movie data dictionary
            
        Returns:
            Created movie object
        """
        movie = Movie(**movie_data)
        db.add(movie)
        db.commit()
        db.refresh(movie)
        return movie


class GenreOperations:
    """Database operations for genres."""
    
    @staticmethod
    def get_all_genres(db: Session) -> List[Genre]:
        """
        Get all genres.
        
        Args:
            db: Database session
            
        Returns:
            List of all genres
        """
        return db.query(Genre).all()
    
    @staticmethod
    def get_genre_by_id(db: Session, genre_id: int) -> Optional[Genre]:
        """
        Get a genre by its ID.
        
        Args:
            db: Database session
            genre_id: Genre ID
            
        Returns:
            Genre object or None if not found
        """
        return db.query(Genre).filter(Genre.id == genre_id).first()
    
    @staticmethod
    def get_genre_by_name(db: Session, name: str) -> Optional[Genre]:
        """
        Get a genre by its name.
        
        Args:
            db: Database session
            name: Genre name
            
        Returns:
            Genre object or None if not found
        """
        return db.query(Genre).filter(Genre.name == name).first()
    
    @staticmethod
    def create_genre(db: Session, name: str, description: str = None) -> Genre:
        """
        Create a new genre.
        
        Args:
            db: Database session
            name: Genre name
            description: Genre description
            
        Returns:
            Created genre object
        """
        genre = Genre(name=name, description=description)
        db.add(genre)
        db.commit()
        db.refresh(genre)
        return genre
    
    @staticmethod
    def get_or_create_genre(db: Session, name: str, description: str = None) -> Genre:
        """
        Get existing genre or create new one.

        Args:
            db: Database session
            name: Genre name
            description: Genre description

        Returns:
            Genre object (existing or new)
        """
        genre = GenreOperations.get_genre_by_name(db, name)
        if genre:
            return genre

        try:
            genre = Genre(name=name, description=description)
            db.add(genre)
            db.commit()
            db.refresh(genre)
            return genre
        except IntegrityError:
            db.rollback()
            genre = GenreOperations.get_genre_by_name(db, name)
            if genre:
                return genre
            raise


class MovieGenreOperations:
    """Database operations for movie-genre relationships."""
    
    @staticmethod
    def add_genre_to_movie(db: Session, movie_id: int, genre_id: int) -> None:
        """
        Add a genre to a movie.

        Args:
            db: Database session
            movie_id: Movie ID
            genre_id: Genre ID

        Raises:
            IntegrityError: If the movie-genre relationship already exists
        """
        try:
            movie_genre = MovieGenre(movie_id=movie_id, genre_id=genre_id)
            db.add(movie_genre)
            db.commit()
        except IntegrityError:
            logger.warning("Genre %d already associated with movie %d", genre_id, movie_id)
            db.rollback()
        except Exception:
            logger.exception("Failed to add genre %d to movie %d", genre_id, movie_id)
            db.rollback()
            raise

    @staticmethod
    def add_genres_to_movie(db: Session, movie_id: int, genre_names: List[str]) -> None:
        """
        Add multiple genres to a movie.

        Args:
            db: Database session
            movie_id: Movie ID
            genre_names: List of genre names

        Raises:
            Exception: If genre creation or association fails
        """
        for genre_name in genre_names:
            genre = GenreOperations.get_or_create_genre(db, genre_name)
            MovieGenreOperations.add_genre_to_movie(db, movie_id, genre.id) 