import csv



# Variables -
with open("movies_export_messy.csv", "r") as file:
    for row in file:
        movie_file = csv.DictReader(file)
print(movie_file)





# Classes and Functions-
class Movie():
    def __init__(self, name:str, release_year:int, genres:list) -> None:
        self.name = name
        self.release_year = release_year
        self.genres = genres



# Tests

# lionking = Movie(name ="Lion King", release_year =2002, genres=["adventure"])

# print(lionking.name, lionking.release_year, *lionking.genres)

# avatar = Movie(name="Avatar", release_year =2007, genres=["sci-fi","adventure"])

# print(avatar.name, avatar.release_year, *avatar.genres)

# if "sci-fi" in avatar.genres:
#     print("True")