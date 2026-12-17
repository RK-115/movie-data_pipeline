from flask import Flask, render_template, request, redirect, url_for
import sqlite3

database = "sql.db"

app = Flask(__name__)

def searchmovies(search_item, column):
    conn = sqlite3.connect(database)
    cursor = conn.cursor()
    
    cursor.execute(f"SELECT * FROM movies WHERE name LIKE ? ORDER BY TRIM({column}) COLLATE NOCASE", ('%' + search_item + '%',))
    data = cursor.fetchall()

    conn.commit()
    cursor.close()

    return data

def getmovies(column):
    conn = sqlite3.connect(database)
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM movies ORDER BY TRIM({column}) COLLATE NOCASE")
    data = cursor.fetchall()
    conn.commit()
    cursor.close()
    return data

def get_genre_count() -> dict:
    conn = sqlite3.connect(database)
    cursor = conn.cursor()

    cursor.execute("SELECT genres FROM movies")
    genres = cursor.fetchall()

    seenhim = {}
    for row in genres:
        genre_string = row[0]
        genre_list = genre_string.split(",")
        for genre in genre_list:
            genre = genre.strip()
            if genre in seenhim:
                seenhim[genre] += 1
            else:
                seenhim[genre] = 1

    return seenhim





@app.route("/")
def homepage():
    genre_counts = get_genre_count()
    return render_template("home.html", genre_counts=genre_counts)

@app.route("/movies")
def movies():

    sort_type = request.args.get("sort")
    if sort_type == "name":
        column = "name"
    elif sort_type == "year":
        column = "release_year"
    else:
        column = "name"

    search_term = request.args.get("search")
    if search_term:
        data = searchmovies(search_term, column)
    else:
        data = getmovies(column)

    return render_template("movies.html", movies=data)

@app.route("/add", methods=["GET", "POST"])
def add_movie():

    if request.method == "POST":
        name = request.form.get("name")
        release_year = request.form.get("release_year")
        genres = request.form.get("genres")
        

        conn = sqlite3.connect(database)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO movies (name, release_year, genres) VALUES (?, ?, ?)",(name, release_year, genres))

        conn.commit()
        cursor.close()
        return redirect(url_for("movies"))

    return render_template("add.html")
    



if __name__ == "__main__":
    app.run(debug=True)
