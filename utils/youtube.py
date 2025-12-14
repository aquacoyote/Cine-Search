import requests
import os
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def get_trailer(movie_name):
    url = "https://www.googleapis.com/youtube/v3/search"
    params = {
       "part": "snippet",
       "q": f"{movie_name} official trailer",
       "key": YOUTUBE_API_KEY,
       "maxResults": 1
    }
    r = requests.get(url, params=params).json()
    try:
       return r['items'][0]['id']['videoId']
    except:
       return None