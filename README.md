# Movie Recommendation System - Backend

A FastAPI-based backend for a simple movie recommendation system that provides genre-based movie recommendations.

## Features

- **Genre-based Recommendations**: Get random movie recommendations based on selected genres
- **Random Recommendations**: Get completely random movie suggestions
- **Movie Management**: CRUD operations for movies and genres
- **RESTful API**: Clean, documented API endpoints
- **SQLite Database**: Lightweight database with SQLAlchemy ORM
- **Seed Data**: Pre-populated with 50+ popular movies across various genres

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── models/                 # Data models and schemas
│   │   ├── __init__.py
│   │   └── movie.py           # Movie, Genre, and API models
│   ├── database/              # Database layer
│   │   ├── __init__.py
│   │   ├── connection.py      # Database connection management
│   │   └── operations.py      # CRUD operations
│   ├── services/              # Business logic layer
│   │   ├── __init__.py
│   │   ├── movie_service.py   # Movie business logic
│   │   └── recommendation_service.py # Recommendation logic
│   ├── api/                   # API routes
│   │   ├── __init__.py
│   │   ├── movies.py          # Movie endpoints
│   │   └── recommendations.py # Recommendation endpoints
│   └── utils/                 # Utilities
│       ├── __init__.py
│       └── seed_data.py       # Database seeding utilities
├── database/                  # SQLite database files
├── requirements.txt           # Python dependencies
├── seed_database.py          # Database seeding script
└── README.md                 # This file
```

## Installation

1. **Clone the repository** (if not already done):
   ```bash
   cd backend
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Seed the database**:
   ```bash
   python seed_database.py
   ```

5. **Start the server**:
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, you can access:
- **Interactive API docs**: http://localhost:8000/docs
- **ReDoc documentation**: http://localhost:8000/redoc

## API Endpoints

### Recommendations

- `POST /api/v1/recommendations/` - Get movie recommendations by genre
- `GET /api/v1/recommendations/random` - Get random movie recommendations
- `GET /api/v1/recommendations/genres` - Get all available genres

### Movies

- `GET /api/v1/movies/` - Get all movies (with pagination)
- `GET /api/v1/movies/{movie_id}` - Get specific movie by ID
- `POST /api/v1/movies/` - Create a new movie

### Health Check

- `GET /` - API information
- `GET /health` - Health check endpoint

## Example Usage

### Get Recommendations by Genre

```bash
curl -X POST "http://localhost:8000/api/v1/recommendations/" \
     -H "Content-Type: application/json" \
     -d '{
       "genres": ["Action", "Sci-Fi"],
       "count": 5
     }'
```

### Get Random Recommendations

```bash
curl "http://localhost:8000/api/v1/recommendations/random?count=10"
```

### Get Available Genres

```bash
curl "http://localhost:8000/api/v1/recommendations/genres"
```

## Database

The system uses SQLite as the database with the following schema:

### Tables

- **movies**: Movie information (id, title, year, description, rating, etc.)
- **genres**: Genre information (id, name, description)
- **movie_genres**: Junction table for many-to-many relationship between movies and genres

### Seed Data

The database comes pre-populated with 50+ popular movies across various genres including:
- Action, Adventure, Comedy, Crime, Drama
- Fantasy, Horror, Romance, Sci-Fi, Thriller
- And many more...

## Development

### Adding New Movies

You can add new movies through the API:

```bash
curl -X POST "http://localhost:8000/api/v1/movies/" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "New Movie",
       "year": 2024,
       "description": "A great new movie",
       "rating": 8.5,
       "genres": ["Action", "Adventure"]
     }'
```

### Modifying Seed Data

To add more movies to the seed data, edit `app/utils/seed_data.py` and add entries to the `SEED_MOVIES` list.

### Database Reset

To reset the database and re-seed:

```bash
python seed_database.py
# Answer 'y' when prompted to clear existing data
```

## Configuration

The application uses environment variables for configuration:

- `DATABASE_URL`: SQLite database URL (default: `sqlite:///./database/movies.db`)

## Error Handling

The API includes comprehensive error handling:
- **400 Bad Request**: Invalid input data
- **404 Not Found**: Resource not found
- **422 Unprocessable Entity**: Validation errors
- **500 Internal Server Error**: Server errors

## Future Enhancements

- User authentication and profiles
- More sophisticated recommendation algorithms
- Movie ratings and reviews
- Advanced filtering options
- PostgreSQL database support
- Docker containerization

## License

This project is part of a learning exercise and can be used for educational purposes. 