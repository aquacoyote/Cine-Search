# CineSearch: Unified Movie Discovery

**CineSearch** is a full-stack web application that solves the problem of fragmented movie information by consolidating plot details, cast, ratings, official trailers, and streaming platform availability into a single, modern dashboard.

##  Key Features

* **Unified Search:** Get complete movie information (Plot, Cast, Director) in one search.
* **Aggregated Ratings:** View ratings from IMDb, Rotten Tomatoes, and Metacritic side-by-side.
* **Embedded Trailers:** Automatically finds and plays official YouTube trailers .
* **Streaming Availability:** Discover where to watch movies (Netflix, Prime, etc.) via JustWatch.
* **Watchlist:** Save your favorite movies locally to your browser .
* **Modern UI:** Responsive interface featuring a "Glassmorphism" design aesthetic.

##  Technology Stack

* **Backend:** Flask (Python) 
* **Frontend:** HTML5, CSS3 (Glassmorphism), JavaScript, Jinja2 
* **APIs:**
    ***OMDb API:** Metadata (Plot, Cast, Ratings) 
    ***YouTube API:** Official Trailers 
    ***JustWatch:** Streaming Provider Info
     
##  How to Run

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/cinesearch.git](https://github.com/yourusername/cinesearch.git)
    cd cinesearch
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up Environment Variables:**
    [cite_start]Create a `.env` file in the root directory and add your API keys[cite: 43, 93]:
    ```env
    OMDB_API_KEY=your_omdb_key_here
    YOUTUBE_API_KEY=your_youtube_key_here
    ```

4.  **Run the application:**
    ```bash
    python app.py
    ```

5.  **Access the App:**
    [cite_start]Open your browser and navigate to: `http://localhost:5000` [cite: 97]

## Project Structure

```text
cinesearch/
├── app.py              # Main Flask application logic
├── static/
│   ├── script.js       # Frontend interactivity & Watchlist logic
│   └── style.css       # Glassmorphism styling
├── templates/
│   ├── home.html       # Landing page
│   ├── movie.html      # Movie details page
│   └── watchlist.html  # Saved movies page
├── utils/
│   ├── omdb.py         # Movie metadata fetching
│   ├── youtube.py      # Trailer fetching
│   └── justwatch.py    # Streaming availability
├── .env                # API keys (Excluded from version control)
└── requirements.txt    # Python dependencies
