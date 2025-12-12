import json
from typing import List, Dict

def load_movies(path: str) -> List[Dict]:

    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_movies(path: str, movies: List[Dict]) -> None:

    with open(path, 'w', encoding='utf-8') as f:
        json.dump(movies, f, ensure_ascii=False, indent=4)

def add_movie(movies: List[Dict], title: str, year: int) -> List[Dict]:

    if not movies:
        new_id = 1
    else:
        new_id = max(movie['id'] for movie in movies) + 1
    new_movie = {
        "id": new_id,
        "title": title,
        "year": year,
        "watched": False
    }
    return movies + [new_movie]

def mark_watched(movies: List[Dict], movie_id: int) -> List[Dict]:

    for movie in movies:
        if movie['id'] == movie_id:
            movie['watched'] = True
            break
    return movies

def find_by_year(movies: List[Dict], year: int) -> List[Dict]:

    return [movie for movie in movies if movie['year'] == year]