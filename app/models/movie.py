"""
Movie data models for the recommendation system.
Contains both SQLAlchemy ORM models and Pydantic schemas.
"""

from datetime import datetime
from typing import List, Optional
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from pydantic import BaseModel, Field

Base = declarative_base()


class Movie(Base):
    """
    SQLAlchemy ORM model for movies table.
    """
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    year = Column(Integer, nullable=False, index=True)
    description = Column(Text)
    rating = Column(Float)
    poster_url = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship with genres through junction table
    genres = relationship("Genre", secondary="movie_genres", back_populates="movies")


class Genre(Base):
    """
    SQLAlchemy ORM model for genres table.
    """
    __tablename__ = "genres"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text)

    # Relationship with movies through junction table
    movies = relationship("Movie", secondary="movie_genres", back_populates="genres")


class MovieGenre(Base):
    """
    Junction table for many-to-many relationship between movies and genres.
    """
    __tablename__ = "movie_genres"

    movie_id = Column(Integer, ForeignKey("movies.id"), primary_key=True)
    genre_id = Column(Integer, ForeignKey("genres.id"), primary_key=True)


# Pydantic schemas for API requests and responses
class GenreBase(BaseModel):
    """Base schema for genre data."""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None


class GenreCreate(GenreBase):
    """Schema for creating a new genre."""
    pass


class GenreResponse(GenreBase):
    """Schema for genre response."""
    id: int

    class Config:
        from_attributes = True


class MovieBase(BaseModel):
    """Base schema for movie data."""
    title: str = Field(..., min_length=1, max_length=255)
    year: int = Field(..., ge=1900, le=2030)
    description: Optional[str] = None
    rating: Optional[float] = Field(None, ge=0.0, le=10.0)
    poster_url: Optional[str] = None


class MovieCreate(MovieBase):
    """Schema for creating a new movie."""
    genres: List[str] = Field(..., min_items=1)


class MovieResponse(MovieBase):
    """Schema for movie response."""
    id: int
    genres: List[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GenreSelectionRequest(BaseModel):
    """Schema for genre selection request."""
    genres: List[str] = Field(..., min_items=1, max_items=5)
    count: int = Field(10, ge=1, le=50)


class RecommendationResponse(BaseModel):
    """Schema for recommendation response."""
    movies: List[MovieResponse]
    total_count: int
    selected_genres: List[str] 