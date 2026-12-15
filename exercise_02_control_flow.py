"""Activity 2: branches and loops."""
import json
from pathlib import Path

def rating_band(rating: float) -> str:
    """Return excellent, good or mixed."""
    raise NotImplementedError("TODO: rating_band")

def available_titles(movies: list[dict]) -> list[str]:
    """Return available titles in order."""
    raise NotImplementedError("TODO: available_titles")

def main():
    movies = json.loads(Path("data/movies.json").read_text(encoding="utf-8"))
    for rating in [5.9, 6.0, 7.9, 8.0]:
        print(rating, rating_band(rating))
    print(available_titles(movies[:4]))

if __name__ == "__main__":
    main()
