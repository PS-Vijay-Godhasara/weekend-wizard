# server_fun.py
from mcp.server.fastmcp import FastMCP
from typing import Optional, Dict, Any, List
import requests, html, json, os

mcp = FastMCP("FunTools")

PREFS_FILE = "user_prefs.json"

def load_prefs() -> Dict[str, Any]:
    if os.path.exists(PREFS_FILE):
        with open(PREFS_FILE, 'r') as f:
            return json.load(f)
    return {"favorite_genres": []}

def save_prefs(prefs: Dict[str, Any]):
    with open(PREFS_FILE, 'w') as f:
        json.dump(prefs, f)

# ---- Geocoding (Open-Meteo) ----
@mcp.tool()
def city_to_coords(city: str) -> Dict[str, Any]:
    """Get coordinates for a city name via Open-Meteo geocoding."""
    r = requests.get("https://geocoding-api.open-meteo.com/v1/search",
                     params={"name": city, "count": 1}, timeout=20)
    r.raise_for_status()
    results = r.json().get("results", [])
    if not results:
        return {"error": "City not found"}
    loc = results[0]
    return {
        "city": loc.get("name"),
        "country": loc.get("country"),
        "latitude": loc.get("latitude"),
        "longitude": loc.get("longitude")
    }

# ---- Weather (Open-Meteo) ----
@mcp.tool()
def get_weather(latitude: float, longitude: float) -> Dict[str, Any]:
    """Current weather at coordinates via Open-Meteo."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,weather_code,wind_speed_10m",
        "timezone": "auto",
    }
    r = requests.get(url, params=params, timeout=20)
    r.raise_for_status()
    return r.json().get("current", {})

# ---- Book recs (Open Library) ----
@mcp.tool()
def book_recs(topic: str, limit: int = 5) -> Dict[str, Any]:
    """Simple book suggestions for a topic via Open Library search."""
    prefs = load_prefs()
    # Enhance topic with user preferences
    if prefs["favorite_genres"]:
        topic += " " + " ".join(prefs["favorite_genres"])
    
    r = requests.get("https://openlibrary.org/search.json",
                     params={"q": topic, "limit": limit}, timeout=20)
    r.raise_for_status()
    docs = r.json().get("docs", [])
    picks: List[Dict[str, Any]] = []
    for d in docs:
        picks.append({
            "title": d.get("title"),
            "author": (d.get("author_name") or ["Unknown"])[0],
            "year": d.get("first_publish_year"),
            "work": d.get("key"),
        })
    return {"topic": topic, "results": picks, "used_preferences": prefs["favorite_genres"]}

@mcp.tool()
def set_preferences(favorite_genres: List[str]) -> Dict[str, Any]:
    """Save user's favorite book genres for personalized recommendations."""
    prefs = load_prefs()
    prefs["favorite_genres"] = favorite_genres
    save_prefs(prefs)
    return {"saved_genres": favorite_genres}

@mcp.tool()
def get_preferences() -> Dict[str, Any]:
    """Get current user preferences."""
    return load_prefs()

# ---- Jokes (JokeAPI) ----
@mcp.tool()
def random_joke() -> Dict[str, Any]:
    """Return a safe, single-line joke."""
    r = requests.get("https://v2.jokeapi.dev/joke/Any?type=single&safe-mode", timeout=20)
    r.raise_for_status()
    data = r.json()
    return {"joke": data.get("joke", "No joke found")}

# ---- Dog pic (Dog CEO) ----
@mcp.tool()
def random_dog() -> Dict[str, Any]:
    """Return a random dog image URL."""
    r = requests.get("https://dog.ceo/api/breeds/image/random", timeout=20)
    r.raise_for_status()
    return r.json()

# ---- (Optional) Trivia (Open Trivia DB) ----
@mcp.tool()
def trivia() -> Dict[str, Any]:
    """Return one multiple-choice trivia question."""
    r = requests.get("https://opentdb.com/api.php?amount=1&type=multiple", timeout=20)
    r.raise_for_status()
    data = r.json().get("results", [])
    if not data: return {"error": "no trivia"}
    q = data[0]
    q["question"] = html.unescape(q["question"])
    q["correct_answer"] = html.unescape(q["correct_answer"])
    q["incorrect_answers"] = [html.unescape(x) for x in q["incorrect_answers"]]
    return q

if __name__ == "__main__":
    mcp.run()  # stdio server