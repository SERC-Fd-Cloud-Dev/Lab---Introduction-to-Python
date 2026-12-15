"""Activity 5: JSON text, files and round trips."""
import json
from pathlib import Path

from tempfile import TemporaryDirectory

def decode_movie(text: str) -> dict:
    """Parse JSON text."""
    raise NotImplementedError("TODO: decode_movie")

def read_movies(path: str | Path) -> list[dict]:
    """Read a JSON file containing movies."""
    raise NotImplementedError("TODO: read_movies")

def write_response(path: str | Path, response: dict) -> None:
    """Write UTF-8 JSON."""
    raise NotImplementedError("TODO: write_response")

def build_response(movies: list[dict]) -> dict:
    """Return count and results."""
    raise NotImplementedError("TODO: build_response")

def main():
    print(decode_movie('{"title":"Moon"}'))
    movies = read_movies("data/movies.json")
    response = build_response(movies)
    with TemporaryDirectory() as folder:
        path = Path(folder) / "response.json"
        write_response(path, response)
        restored = json.loads(path.read_text(encoding="utf-8"))
        print("Count:", restored["count"])
        print("Round trip:", restored == response)

if __name__ == "__main__":
    main()
