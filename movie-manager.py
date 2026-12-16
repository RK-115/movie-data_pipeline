import sqlite3

from movie import Movie, load_movies

movies = load_movies("movies_export_messy.csv")

conn = sqlite3.connect("sql.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS movies (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, release_year INTEGER, genres TEXT )")

def insert(movie) -> None:
    """inserts a value into the database"""

    if not movie_exists() :
        cursor.execute("INSERT INTO movies (name, release_year, genres) VALUES (?, ?, ?)", (movie.name, movie.release_year, "|".join(movie.genres)))


def get_movie_name(getal:int) -> str : 
    """Gets a movie name out the table MOVIEs"""
    cursor.execute("SELECT name FROM movies WHERE id = ?",(getal,))
    row = cursor.fetchone()
    if row is None:
        return "No movie with that id..."
    return row[0]

def movie_exists(name) -> bool:
    cursor.execute("SELECT name FROM movies WHERE name = ?", (name,))
    row = cursor.fetchone()
    return row is not None

def remove_movie() -> None:
    """removes a row"""
    cursor.execute("SELECT name FROM movies")
    for row in cursor.fetchall():
        print(row[0])

    removeChoice = input("What movie will you remove?: ").lower()
    if movie_exists(removeChoice):
        cursor.execute("DELETE FROM movies WHERE name = ?",(removeChoice,))
        conn.commit()
        print("Succesfully deleted ",removeChoice,"!")
    else:
        print("Movie does not exist in the database.")

def main():
    while True:
        choice = input("Want to Insert a movie, delete, Get or Stop [I/D/G/S]: ").lower()

        if choice == "i":
            namechoice = input("Insert movie name: ").lower()
            if movie_exists(namechoice):
                print("Movie already exists!")
            else:
                release_year_choice = input("Insert movie release year: ")
                if release_year_choice.isdigit():
                    cursor.execute("FROM")
                insert(namechoice)
        elif choice == "d":
            remove_movie()
        elif choice == "s":
            break
        elif choice == "g":
            idchoice = input("Insert movie ID: ").lower()
            if idchoice.isdigit():
                print(get_movie_name(int(idchoice)))
            else:
                print("invalid input!")
        else:
            print("Invalid input!")

cursor.execute("SELECT COUNT(*) from movies")
row = cursor.fetchone()
print(row)


for movie in movies:
    if not movie_exists(movie.name):
        insert(movie)

conn.commit()
conn.close()