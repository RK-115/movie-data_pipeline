import csv



# Classes and Functions-
class Movie():
    def __init__(self, name:str, release_year:int, genres:list) -> None:
        self.name = name
        try:
            self.release_year = int(release_year)
        except ValueError:
            self.release_year = None
        self.genres = genres.split("|")
    def __str__(self):
        return f"Movie name:{self.name}, Release Date:{self.release_year}, Genres:{', '.join(self.genres)}"

movies = []
# create movie instances
with open("movies_export_messy.csv", "r") as file:
    rows = csv.DictReader(file)
    for row in rows:
        movie = (Movie(name =row["title"], release_year=row["release_year"], genres=row["genres"]))
        if movie.release_year is not None:
            movies.append(movie)
print(movies[0])


# Tests

# lionking = Movie(name ="Lion King", release_year =2002, genres=["adventure"])

# print(lionking.name, lionking.release_year, *lionking.genres)

# avatar = Movie(name="Avatar", release_year =2007, genres=["sci-fi","adventure"])

# print(avatar.name, avatar.release_year, *avatar.genres)

# if "sci-fi" in avatar.genres:
#     print("True")