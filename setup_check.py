"""Check the intended interpreter and local catalogue without changing files."""
import json
import sys
from pathlib import Path

def main():
    print("Interpreter:", sys.executable)
    print("Python:", sys.version.split()[0])
    if sys.version_info[:2] != (3, 14):
        print("NOT READY: Select Python 3.14 for this lab.")
        return 1
    try:
        movies = json.loads(Path("data/movies.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print("NOT READY:", error)
        return 1
    if not isinstance(movies, list) or len(movies) != 6:
        print("NOT READY: Expected six film records.")
        return 1
    print("READY: Your environment is ready for the lesson.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
