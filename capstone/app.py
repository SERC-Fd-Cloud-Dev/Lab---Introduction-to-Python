"""Run from the root: python -m capstone.app [optional-file]"""
import json
import sys
from capstone.movie_tools import load_movies, catalogue_response, highest_rated

def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else "data/movies.json"
    # TODO: load, handle expected error, prompt, search, display and return status.
    print("TODO: implement main")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
