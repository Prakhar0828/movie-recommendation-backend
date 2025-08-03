#!/usr/bin/env python3
"""
Database seeding script for the movie recommendation system.
Run this script to populate the database with initial movie and genre data.
"""

import sys
import os
from pathlib import Path

# Add the current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

try:
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from app.models.movie import Base, Movie, Genre, MovieGenre
    from app.database.operations import MovieOperations, GenreOperations, MovieGenreOperations
except ImportError as e:
    print(f"Import error: {e}")
    print("Please make sure all dependencies are installed:")
    print("pip install -r requirements.txt")
    sys.exit(1)


# Seed data for popular movies
SEED_MOVIES = [
    {
        "title": "The Shawshank Redemption",
        "year": 1994,
        "description": "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.",
        "rating": 9.3,
        "genres": ["Drama", "Crime"]
    },
    {
        "title": "The Godfather",
        "year": 1972,
        "description": "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant son.",
        "rating": 9.2,
        "genres": ["Crime", "Drama"]
    },
    {
        "title": "The Dark Knight",
        "year": 2008,
        "description": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice.",
        "rating": 9.0,
        "genres": ["Action", "Crime", "Drama"]
    },
    {
        "title": "Pulp Fiction",
        "year": 1994,
        "description": "The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner bandits intertwine in four tales of violence and redemption.",
        "rating": 8.9,
        "genres": ["Crime", "Drama"]
    },
    {
        "title": "Fight Club",
        "year": 1999,
        "description": "An insomniac office worker and a devil-may-care soapmaker form an underground fight club that evolves into something much, much more.",
        "rating": 8.8,
        "genres": ["Drama"]
    },
    {
        "title": "Inception",
        "year": 2010,
        "description": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.",
        "rating": 8.8,
        "genres": ["Action", "Adventure", "Sci-Fi"]
    },
    {
        "title": "The Matrix",
        "year": 1999,
        "description": "A computer programmer discovers that reality as he knows it is a simulation created by machines, and joins a rebellion to break free.",
        "rating": 8.7,
        "genres": ["Action", "Sci-Fi"]
    },
    {
        "title": "Goodfellas",
        "year": 1990,
        "description": "The story of Henry Hill and his life in the mob, covering his relationship with his wife Karen Hill and his mob partners Jimmy Conway and Tommy DeVito.",
        "rating": 8.7,
        "genres": ["Biography", "Crime", "Drama"]
    },
    {
        "title": "The Silence of the Lambs",
        "year": 1991,
        "description": "A young F.B.I. cadet must receive the help of an incarcerated and manipulative cannibal killer to help catch another serial killer, a madman who skins his victims.",
        "rating": 8.6,
        "genres": ["Crime", "Drama", "Thriller"]
    },
    {
        "title": "Interstellar",
        "year": 2014,
        "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
        "rating": 8.6,
        "genres": ["Adventure", "Drama", "Sci-Fi"]
    },
    {
        "title": "The Departed",
        "year": 2006,
        "description": "An undercover cop and a mole in the police attempt to identify each other while infiltrating an Irish gang in South Boston.",
        "rating": 8.5,
        "genres": ["Crime", "Drama", "Thriller"]
    },
    {
        "title": "Gladiator",
        "year": 2000,
        "description": "A former Roman General sets out to exact vengeance against the corrupt emperor who murdered his family and sent him into slavery.",
        "rating": 8.5,
        "genres": ["Action", "Adventure", "Drama"]
    },
    {
        "title": "The Lion King",
        "year": 1994,
        "description": "Lion prince Simba and his father are targeted by his bitter uncle, who wants to ascend the throne himself.",
        "rating": 8.5,
        "genres": ["Animation", "Adventure", "Drama"]
    },
    {
        "title": "The Green Mile",
        "year": 1999,
        "description": "The lives of guards on Death Row are affected by one of their charges: a black man accused of child murder and rape, yet who has a mysterious gift.",
        "rating": 8.6,
        "genres": ["Crime", "Drama", "Fantasy"]
    },
    {
        "title": "Forrest Gump",
        "year": 1994,
        "description": "The presidencies of Kennedy and Johnson, the Vietnam War, the Watergate scandal and other historical events unfold from the perspective of an Alabama man with an IQ of 75.",
        "rating": 8.8,
        "genres": ["Drama", "Romance"]
    },
    {
        "title": "The Lord of the Rings: The Fellowship of the Ring",
        "year": 2001,
        "description": "A meek Hobbit from the Shire and eight companions set out on a journey to destroy the powerful One Ring and save Middle-earth from the Dark Lord Sauron.",
        "rating": 8.8,
        "genres": ["Action", "Adventure", "Drama", "Fantasy"]
    },
    {
        "title": "The Lord of the Rings: The Return of the King",
        "year": 2003,
        "description": "Gandalf and Aragorn lead the World of Men against Sauron's army to draw his gaze from Frodo and Sam as they approach Mount Doom with the One Ring.",
        "rating": 8.9,
        "genres": ["Action", "Adventure", "Drama", "Fantasy"]
    },
    {
        "title": "The Good, the Bad and the Ugly",
        "year": 1966,
        "description": "A bounty hunting scam joins two men in an uneasy alliance against a third in a race to find a fortune in gold buried in a remote cemetery.",
        "rating": 8.8,
        "genres": ["Adventure", "Western"]
    },
    {
        "title": "Schindler's List",
        "year": 1993,
        "description": "In German-occupied Poland during World War II, industrialist Oskar Schindler gradually becomes concerned for his Jewish workforce after witnessing their persecution by the Nazis.",
        "rating": 8.9,
        "genres": ["Biography", "Drama", "History"]
    },
    {
        "title": "12 Angry Men",
        "year": 1957,
        "description": "A jury holdout attempts to prevent a miscarriage of justice by forcing his colleagues to reconsider the evidence.",
        "rating": 8.9,
        "genres": ["Crime", "Drama"]
    },
    {
        "title": "The Shining",
        "year": 1980,
        "description": "A family heads to an isolated hotel for the winter where a sinister presence influences the father into violence, while his psychic son sees horrific forebodings from both past and future.",
        "rating": 8.4,
        "genres": ["Drama", "Horror"]
    },
    {
        "title": "The Exorcist",
        "year": 1973,
        "description": "When a 12-year-old girl is possessed by a mysterious entity, her mother seeks the help of two priests to save her.",
        "rating": 8.0,
        "genres": ["Horror"]
    },
    {
        "title": "A Clockwork Orange",
        "year": 1971,
        "description": "In the future, a sadistic gang leader is imprisoned and volunteers for a conduct-aversion experiment, but it doesn't go as planned.",
        "rating": 8.3,
        "genres": ["Crime", "Drama", "Sci-Fi"]
    },
    {
        "title": "The Grand Budapest Hotel",
        "year": 2014,
        "description": "A writer encounters the owner of an aging high-class hotel, who tells him of his early years serving as a lobby boy in the hotel's glorious years under an exceptional concierge.",
        "rating": 8.1,
        "genres": ["Adventure", "Comedy", "Drama"]
    },
    {
        "title": "La La Land",
        "year": 2016,
        "description": "While navigating their careers in Los Angeles, a pianist and an actress fall in love while attempting to reconcile their aspirations for the future.",
        "rating": 8.0,
        "genres": ["Comedy", "Drama", "Musical", "Romance"]
    },
    {
        "title": "The Big Lebowski",
        "year": 1998,
        "description": "Jeff 'The Dude' Lebowski, mistaken for a millionaire of the same name, seeks restitution for his ruined rug and enlists his bowling buddies to help get it.",
        "rating": 8.1,
        "genres": ["Comedy", "Crime", "Sport"]
    },
    {
        "title": "Monty Python and the Holy Grail",
        "year": 1975,
        "description": "King Arthur and his Knights of the Round Table embark on a surreal, low-budget search for the Holy Grail, encountering many very silly obstacles.",
        "rating": 8.2,
        "genres": ["Adventure", "Comedy", "Fantasy"]
    },
    {
        "title": "The Princess Bride",
        "year": 1987,
        "description": "While home sick in bed, a young boy's grandfather reads him the story of a farmboy-turned-pirate who encounters numerous obstacles, enemies and allies in his quest to be reunited with his true love.",
        "rating": 8.0,
        "genres": ["Adventure", "Family", "Fantasy", "Romance"]
    },
    {
        "title": "Back to the Future",
        "year": 1985,
        "description": "Marty McFly, a 17-year-old high school student, is accidentally sent thirty years into the past in a time-traveling DeLorean invented by his close friend, the eccentric scientist Doc Brown.",
        "rating": 8.5,
        "genres": ["Adventure", "Comedy", "Sci-Fi"]
    },
    {
        "title": "Raiders of the Lost Ark",
        "year": 1981,
        "description": "In 1936, archaeologist and adventurer Indiana Jones is hired by the U.S. government to find the Ark of the Covenant before Adolf Hitler's Nazis can obtain its awesome powers.",
        "rating": 8.4,
        "genres": ["Action", "Adventure"]
    },
    {
        "title": "Jurassic Park",
        "year": 1993,
        "description": "A pragmatic paleontologist visiting an almost complete theme park is tasked with protecting a couple of kids after a power failure causes the park's cloned dinosaurs to run loose.",
        "rating": 8.5,
        "genres": ["Action", "Adventure", "Sci-Fi"]
    },
    {
        "title": "E.T. the Extra-Terrestrial",
        "year": 1982,
        "description": "A troubled child summons the courage to help a friendly alien escape Earth and return to his home world.",
        "rating": 7.8,
        "genres": ["Adventure", "Family", "Sci-Fi"]
    },
    {
        "title": "The Terminator",
        "year": 1984,
        "description": "A human soldier is sent from 2029 to 1984 to stop an almost indestructible cyborg killing machine, sent from the same year, which has been programmed to execute a young woman whose unborn son is the key to humanity's future salvation.",
        "rating": 8.0,
        "genres": ["Action", "Sci-Fi"]
    },
    {
        "title": "Terminator 2: Judgment Day",
        "year": 1991,
        "description": "A cyborg, identical to the one who failed to kill Sarah Connor, must now protect her ten-year-old son John from an even more advanced and powerful cyborg.",
        "rating": 8.6,
        "genres": ["Action", "Sci-Fi"]
    },
    {
        "title": "Alien",
        "year": 1979,
        "description": "The crew of a commercial spacecraft encounter a deadly lifeform after investigating a mysterious transmission of unknown origin.",
        "rating": 8.4,
        "genres": ["Horror", "Sci-Fi"]
    },
    {
        "title": "Aliens",
        "year": 1986,
        "description": "Ellen Ripley is rescued by a deep salvage team after being in hypersleep for 57 years. The moon that the Nostromo visited has been colonized, but contact is lost.",
        "rating": 8.3,
        "genres": ["Action", "Adventure", "Horror", "Sci-Fi"]
    },
    {
        "title": "Blade Runner",
        "year": 1982,
        "description": "A blade runner must pursue and terminate four replicants who stole a ship in space, and have returned to Earth to find their creator.",
        "rating": 8.1,
        "genres": ["Action", "Drama", "Sci-Fi", "Thriller"]
    },
    {
        "title": "The Thing",
        "year": 1982,
        "description": "A research team in Antarctica is hunted by a shape-shifting alien that assumes the appearance of its victims.",
        "rating": 8.1,
        "genres": ["Horror", "Mystery", "Sci-Fi"]
    },
    {
        "title": "Halloween",
        "year": 1978,
        "description": "Fifteen years after murdering his sister on Halloween night 1963, Michael Myers escapes from a mental hospital and returns to the small town of Haddonfield, Illinois to kill again.",
        "rating": 7.7,
        "genres": ["Horror", "Thriller"]
    },
    {
        "title": "A Nightmare on Elm Street",
        "year": 1984,
        "description": "The monstrous spirit of a slain janitor seeks revenge by invading the dreams of teenagers whose parents were responsible for his untimely death.",
        "rating": 7.4,
        "genres": ["Horror"]
    },
    {
        "title": "The Conjuring",
        "year": 2013,
        "description": "Paranormal investigators Ed and Lorraine Warren work to help a family terrorized by a dark presence in their farmhouse.",
        "rating": 7.5,
        "genres": ["Horror", "Mystery", "Thriller"]
    },
    {
        "title": "Get Out",
        "year": 2017,
        "description": "A young African-American visits his white girlfriend's parents for the weekend, where his simmering uneasiness about their reception of him eventually reaches a boiling point.",
        "rating": 7.7,
        "genres": ["Horror", "Mystery", "Thriller"]
    },
    {
        "title": "The Notebook",
        "year": 2004,
        "description": "A poor yet passionate young man falls in love with a rich young woman, giving her a sense of freedom, but they are soon separated because of their social differences.",
        "rating": 7.8,
        "genres": ["Drama", "Romance"]
    },
    {
        "title": "Titanic",
        "year": 1997,
        "description": "A seventeen-year-old aristocrat falls in love with a kind but poor artist aboard the luxurious, ill-fated R.M.S. Titanic.",
        "rating": 7.9,
        "genres": ["Drama", "Romance"]
    },
    {
        "title": "Casablanca",
        "year": 1942,
        "description": "A cynical expatriate American cafe owner struggles to decide whether or not to help his former lover and her fugitive husband escape the Nazis in French Morocco.",
        "rating": 8.5,
        "genres": ["Drama", "Romance", "War"]
    },
    {
        "title": "Gone with the Wind",
        "year": 1939,
        "description": "A manipulative woman and a roguish man conduct a turbulent romance during the American Civil War and Reconstruction periods.",
        "rating": 8.1,
        "genres": ["Drama", "History", "Romance", "War"]
    }
]


def setup_database():
    """
    Set up the database connection and create tables.
    """
    # Database path relative to the backend directory
    database_path = current_dir / "database" / "movies.db"
    database_path.parent.mkdir(exist_ok=True)
    
    # Create database URL
    database_url = f"sqlite:///{database_path}"
    print(f"Database path: {database_path}")
    
    # Create engine
    engine = create_engine(
        database_url,
        connect_args={"check_same_thread": False},
        echo=False
    )
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    # Create session factory
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    return SessionLocal


def clear_database(db_session):
    """
    Clear all data from the database.
    """
    print("Clearing database...")
    
    try:
        # Delete in correct order to respect foreign key constraints
        db_session.query(MovieGenre).delete()
        db_session.query(Movie).delete()
        db_session.query(Genre).delete()
        
        db_session.commit()
        print("Database cleared successfully!")
    except Exception as e:
        print(f"Error clearing database: {e}")
        db_session.rollback()
        raise


def seed_database(db_session):
    """
    Seed the database with initial movie and genre data.
    """
    print("Starting database seeding...")
    
    # Create genres first
    all_genres = set()
    for movie in SEED_MOVIES:
        all_genres.update(movie["genres"])
    
    genre_map = {}
    for genre_name in all_genres:
        # Check if genre already exists
        existing_genre = db_session.query(Genre).filter(Genre.name == genre_name).first()
        if existing_genre:
            genre_map[genre_name] = existing_genre
            print(f"Found existing genre: {genre_name}")
        else:
            genre = Genre(name=genre_name)
            db_session.add(genre)
            db_session.commit()
            db_session.refresh(genre)
            genre_map[genre_name] = genre
            print(f"Created new genre: {genre_name}")
    
    # Create movies
    movies_created = 0
    for movie_data in SEED_MOVIES:
        # Check if movie already exists
        existing_movie = db_session.query(Movie).filter(Movie.title == movie_data["title"]).first()
        if existing_movie:
            print(f"Movie already exists: {movie_data['title']}")
            continue
        
        # Extract genres and create movie
        genres = movie_data.pop("genres")
        movie = Movie(**movie_data)
        db_session.add(movie)
        db_session.commit()
        db_session.refresh(movie)
        
        # Add genres to movie
        for genre_name in genres:
            genre = genre_map[genre_name]
            movie_genre = MovieGenre(movie_id=movie.id, genre_id=genre.id)
            db_session.add(movie_genre)
        
        db_session.commit()
        movies_created += 1
        print(f"Created movie: {movie.title} ({', '.join(genres)})")
    
    print(f"Database seeding completed! Created {movies_created} movies across {len(all_genres)} genres.")


def main():
    """
    Main function to seed the database.
    """
    print("Movie Recommendation System - Database Seeder")
    print("=" * 50)
    
    try:
        # Set up database
        SessionLocal = setup_database()
        db_session = SessionLocal()
        
        # Check if database is empty
        movie_count = db_session.query(Movie).count()
        
        if movie_count > 0:
            print(f"Database already contains {movie_count} movies. Skipping seeding.")
        else:
            print("Database is empty. Starting seeding process...")
            # Seed the database
            seed_database(db_session)
            print("\nDatabase seeding completed successfully!")
        
        print("You can now start the FastAPI server with: uvicorn app.main:app --reload")
        
    except Exception as e:
        print(f"Error during database seeding: {e}")
        sys.exit(1)
    finally:
        if 'db_session' in locals():
            db_session.close()


if __name__ == "__main__":
    main() 