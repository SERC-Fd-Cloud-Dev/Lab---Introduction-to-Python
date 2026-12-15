"""Activity 3: nested collections."""
import json
from pathlib import Path

def director_name(movie: dict) -> str:
    """Read the required nested director."""
    raise NotImplementedError("TODO: director_name")

def runtime_or_unknown(movie: dict) -> object:
    """Return runtime or unknown when absent."""
    raise NotImplementedError("TODO: runtime_or_unknown")

def summaries(movies: list[dict]) -> list[str]:
    """Return title (year) labels in source order."""
    raise NotImplementedError("TODO: summaries")

def genre_counts(movies: list[dict]) -> dict:
    """Return counts for every genre."""
    raise NotImplementedError("TODO: genre_counts")

def main():
    movies = json.loads(Path("data/movies.json").read_text(encoding="utf-8"))
    print(director_name(movies[0]))
    print(runtime_or_unknown(movies[0]))
    print(summaries(movies[:3]))
    print(genre_counts(movies[:3]))

if __name__ == "__main__":
    main()
