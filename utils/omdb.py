import requests
import os
from dotenv import load_dotenv


load_dotenv()


API_KEY = os.getenv("OMDB_API_KEY")
BASE_URL = "http://www.omdbapi.com/"

def search_movies(query):
    params = {
       "apikey": API_KEY,
       "s": query
    }
    r = requests.get(BASE_URL, params=params).json()
    return r.get("Search", [])

def get_movie_details(imdb_id):
    params = {
      "apikey": API_KEY,
      "i": imdb_id,
      "plot": "short"
    }
    return requests.get(BASE_URL, params=params).json()