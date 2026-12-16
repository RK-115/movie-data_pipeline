import csv


class Movie():
    """
    attributes a name, release year and genre/s to an instance when called
    """
    def __init__(self, name:str, release_year:int, genres:list) -> None:
        self.name = name
        try:
            self.release_year = int(release_year)
        except ValueError:
            self.release_year = None
        self.genres = genres.split("|")
    def __str__(self):
        return f"Movie name:{self.name}, Release Date:{self.release_year}, Genres:{', '.join(self.genres)}"


# create movie instances and append to list called movies
def load_movies(filename:str) -> list:
    """
    This function reads the data checks for duplicates or faulty data
    and appends to a list
    """
    with open(filename, "r") as file:
        
        movies = []
        rows = csv.DictReader(file)
        seen_movies = set()

        for row in rows:
            movie = (Movie(name =row["title"], release_year=row["release_year"], genres=row["genres"]))
            normalized = movie.name.lower().strip()
            if normalized not in seen_movies:
                seen_movies.add(normalized)
                if movie.release_year is not None:
                    movies.append(movie)
    return movies
