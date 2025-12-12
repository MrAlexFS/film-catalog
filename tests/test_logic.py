import os
import tempfile
from logic import load_movies, add_movie, mark_watched, find_by_year

def test_load_movies_file_not_exists():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, 'nonexistent.json')
        movies = load_movies(path)
        assert movies == []

def test_add_movie():
    movies = []
    movies = add_movie(movies, "Inception", 2010)
    assert len(movies) == 1
    assert movies[0]['title'] == "Inception"
    assert movies[0]['year'] == 2010
    assert movies[0]['id'] == 1
    assert movies[0]['watched'] is False

    movies = add_movie(movies, "Interstellar", 2014)
    assert movies[1]['id'] == 2

def test_mark_watched():
    movies = [{"id": 1, "title": "Test", "year": 2020, "watched": False}]
    movies = mark_watched(movies, 1)
    assert movies[0]['watched'] is True

    movies = mark_watched(movies, 999)  # несуществующий ID
    assert len(movies) == 1  # список не изменился по содержанию

def test_find_by_year():
    movies = [
        {"id": 1, "title": "A", "year": 2000, "watched": False},
        {"id": 2, "title": "B", "year": 2001, "watched": True},
        {"id": 3, "title": "C", "year": 2000, "watched": False},
    ]
    result = find_by_year(movies, 2000)
    assert len(result) == 2
    assert all(m['year'] == 2000 for m in result)
    assert result[0]['title'] == "A"