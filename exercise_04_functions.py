"""Activity 4: return contracts."""
import json
from pathlib import Path

def summarise_movie(movie: dict) -> str:
    """Return title (year)."""
    raise NotImplementedError("TODO: summarise_movie")

def filter_by_rating(movies: list[dict], minimum: float) -> list[dict]:
    """Return records at or above minimum."""
    raise NotImplementedError("TODO: filter_by_rating")

def find_movie(movies: list[dict], movie_id: int) -> dict | None:
    """Find by ID or return None."""
    raise NotImplementedError("TODO: find_movie")

def main():
    movies = json.loads(Path("data/movies.json").read_text(encoding="utf-8"))
    print(summarise_movie(movies[0]))
    print(filter_by_rating(movies, 8.0))
    print(filter_by_rating(movies, 9.0))
    print(find_movie(movies, 4))
    print(find_movie(movies, 99))

if __name__ == "__main__":
    main()
