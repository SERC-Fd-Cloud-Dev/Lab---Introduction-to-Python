"""Activity 6: validate incoming fields."""

def validate_movie(payload: dict) -> dict:
    """Return a cleaned copy or raise a field-specific ValueError."""
    raise NotImplementedError("TODO: validate_movie")

def main():
    record = {"title": " Moon ", "year": 2009, "rating": 7.8, "available": False}
    print(validate_movie(record))
    invalid = record.copy()
    invalid["year"] = "2009"
    try:
        validate_movie(invalid)
    except ValueError as error:
        print(error)

if __name__ == "__main__":
    main()
