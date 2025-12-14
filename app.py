from flask import Flask, render_template, request
from utils.omdb import search_movies, get_movie_details
from utils.youtube import get_trailer
from utils.justwatch import get_providers


app = Flask(__name__)




@app.route("/")
def home():
    return render_template("home.html")




@app.route("/search")
def search():
    query = request.args.get("q")
    movies = []


    if query:
       movies = search_movies(query)


    return render_template(
        "search.html",
         movies=movies,
        query=query
)




@app.route("/movie/<imdb_id>")
def movie(imdb_id):
    details = get_movie_details(imdb_id)


    trailer = None
    providers = []


    if details and details.get("Title"):
        trailer = get_trailer(details["Title"])
        providers = get_providers(details["Title"])


    return render_template(
       "movie.html",
        movie=details,
        trailer=trailer,
        providers=providers
)
@app.route("/suggest")
def suggest():
    query = request.args.get("q", "")
    if not query:
        return {"results": []}


    movies = search_movies(query)


    suggestions = []
    for m in movies[:5]:
         suggestions.append({
         "title": m.get("Title"),
         "imdbID": m.get("imdbID")
        })


    return {"results": suggestions}

@app.route("/watchlist")
def watchlist():
    return render_template("watchlist.html")

if __name__ == "__main__":
   app.run(debug=True)