import sqlite3
import os
from movie import load_movies

movies = load_movies("movies_export_messy.csv")

conn = sqlite3.connect("sql.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS movies (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, release_year INTEGER, genres TEXT )")

cursor.execute("SELECT COUNT(*) FROM movies")
count_before = cursor.fetchone()[0]

if count_before == 0:
    print("Succesfully created database and inserted items!")
else:
    print("Database has already been created and files have been imported!\n" \
    "check (sql.db)")
def insert(movie) -> None:
    """
    inserts a movie into the database
    """
    if not movie_exists(movie.name) :
        cursor.execute("INSERT INTO movies (name, release_year, genres) VALUES (?, ?, ?)", (movie.name, movie.release_year, "|".join(movie.genres)))
        conn.commit()

def movie_exists(name) -> bool:
    """
    checks if a movie exists based on the fact that tuple wil return as true and no value as None
    """
    cursor.execute("SELECT name FROM movies WHERE name = ?", (name,))
    row = cursor.fetchone()
    return row is not None

def insert_movies_into_database(movies):
    """
    Inserts the movies from the csv file into the database
    """
    for movie in movies:
        if not movie_exists(movie.name):
            insert(movie)



