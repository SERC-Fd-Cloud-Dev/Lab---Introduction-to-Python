"""Movie guessing game. Run: python -m homework.homework_starter"""
from capstone.movie_tools import load_movies

def search_titles(movies: list[dict], query: str, limit_text: str) -> dict:
    """Return trimmed query, count and full records after filtering and limiting."""
    raise NotImplementedError("TODO: search_titles")

def check_guess(movie: dict, guess: str) -> bool:
    """Check the whole title, ignoring case and outer whitespace."""
    raise NotImplementedError("TODO: check_guess")

def main() -> int:
    # TODO: load catalogue, host search, choose first result, show clues and run guesses.
    print("TODO: implement game")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
