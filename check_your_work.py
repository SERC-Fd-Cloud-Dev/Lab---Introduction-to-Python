"""Formative behaviour checks. Run from the repository root.
Optional argument 1–7 checks just that milestone.
"""
import copy
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

def movies():
    return json.loads(Path("data/movies.json").read_text(encoding="utf-8"))

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def titles(records):
    return [record["title"] for record in records]

def rejects(call, field):
    try:
        call()
    except ValueError as error:
        require(field.casefold() in str(error).casefold(), f"Expected error mentioning {field}: {error}")
    else:
        raise AssertionError(f"Expected ValueError for {field}")

def first():
    from exercise_01_basics import describe_movie
    for args, expected in [
        ((" arrival ", "2016", 7.9), {"title":"Arrival","year":2016,"highly_rated":True,"summary":"Arrival (2016) - 7.9/10"}),
        ((" moon ", "2009", 7.4), {"title":"Moon","year":2009,"highly_rated":False,"summary":"Moon (2009) - 7.4/10"}),
        ((" moon ", "2009", 7.5), {"title":"Moon","year":2009,"highly_rated":True,"summary":"Moon (2009) - 7.5/10"}),
    ]:
        actual = describe_movie(*args)
        require(actual == expected and type(actual["year"]) is int and type(actual["highly_rated"]) is bool, f"describe_movie{args}: expected {expected}, got {actual}")

def second():
    from exercise_02_control_flow import rating_band, available_titles
    for value, expected in [(5.9,"mixed"),(6.0,"good"),(7.9,"good"),(8.0,"excellent"),(8.6,"excellent")]:
        require(rating_band(value) == expected, f"rating {value} should be {expected}")
    source = movies()[:4]
    before = copy.deepcopy(source)
    require(available_titles(source) == ["Arrival","Spirited Away","The Martian"], "First four available titles")
    require(available_titles([]) == [], "Empty source should give []")
    require(source == before, "Do not mutate source")

def third():
    from exercise_03_collections import director_name, runtime_or_unknown, summaries, genre_counts
    source = movies()[:3]
    before = copy.deepcopy(source)
    require(director_name(source[0]) == "Denis Villeneuve", "Nested director")
    require(runtime_or_unknown(source[0]) == "unknown", "Missing runtime")
    require(runtime_or_unknown({"runtime":None}) is None, "Present None is not missing")
    require(summaries(source) == ["Arrival (2016)","Spirited Away (2001)","Hidden Figures (2016)"], "Summaries in order")
    require(genre_counts(source) == {"Science Fiction":1,"Drama":2,"Animation":1,"Fantasy":1,"History":1}, "Count all genres")
    require(summaries([]) == [] and genre_counts([]) == {}, "Empty source")
    require(source == before, "Do not mutate source")

def fourth():
    from exercise_04_functions import summarise_movie, filter_by_rating, find_movie
    source = movies()
    before = copy.deepcopy(source)
    require(summarise_movie(source[0]) == "Arrival (2016)", "Return a title label")
    result = filter_by_rating(source, 8.0)
    require(result == [source[1], source[3]], "Include exact minimum; return full records")
    require(filter_by_rating(source, 9.0) == [], "Empty filter")
    require(find_movie(source, 4) == source[3] and find_movie(source, 99) is None, "ID lookup and missing ID")
    require(find_movie(source[::-1], 1) == source[0], "ID is not list position")
    require(source == before, "Do not mutate source")

def fifth():
    from exercise_05_json import decode_movie, read_movies, write_response, build_response
    source = movies()
    require(decode_movie('{"available":false,"poster":null}') == {"available":False,"poster":None}, "Decode text")
    require(read_movies("data/movies.json") == source, "Read six records")
    response = build_response(source)
    require(response == {"count":6,"results":source}, "Correct response")
    require(build_response([]) == {"count":0,"results":[]}, "Empty response")
    with TemporaryDirectory() as folder:
        path = Path(folder) / "roundtrip.json"
        require(write_response(path, response) is None, "Writing returns None")
        require(json.loads(path.read_text(encoding="utf-8")) == response, "Round trip")

def sixth():
    from exercise_06_validation import validate_movie
    source = {"title":" Moon ","year":1888,"rating":0,"available":False,"extra":1}
    before = copy.deepcopy(source)
    cleaned = validate_movie(source)
    require(cleaned == {**source,"title":"Moon"} and cleaned is not source and source == before, "Return a cleaned copy")
    require(validate_movie({**source,"year":2100,"rating":10})["rating"] == 10, "Inclusive upper bounds")
    for field, value in [("title"," "),("title",3),("year","2018"),("year",1887),("year",2101),("year",True),("rating",-0.1),("rating",10.1),("rating",True),("rating",float("nan")),("available","false")]:
        rejects(lambda: validate_movie({**source,field:value}), field)
    for field in ["title","year","rating","available"]:
        rejects(lambda: validate_movie({k:v for k,v in source.items() if k != field}), field)
    rejects(lambda: validate_movie([]), "payload")

def cli(module, input_text="", *args):
    return subprocess.run([sys.executable,"-m",module,*args],input=input_text,text=True,capture_output=True,timeout=5)

def seventh():
    from capstone.movie_tools import filter_by_genre, highest_rated, catalogue_response, load_movies
    source = movies()
    before = copy.deepcopy(source)
    expected = [source[0],source[3],source[5]]
    require(filter_by_genre(source," science FICtion ") == expected, "Whole genre, trim and casefold")
    require(filter_by_genre(source,"sci") == [], "Reject partial genre")
    require(filter_by_genre(source," ") == source and filter_by_genre(source," ") is not source, "Blank selects all in new list")
    require(highest_rated(expected) == source[3] and highest_rated([]) is None, "Maximum and empty case")
    require(highest_rated(source) == source[1], "Maximum overall")
    require(highest_rated([source[2],source[4]]) == source[2], "Keep first on ties")
    require(catalogue_response(source," Drama ") == {"query":{"genre":"Drama"},"count":2,"results":[source[0],source[2]]}, "Response contract")
    require(catalogue_response(source,"western") == {"query":{"genre":"western"},"count":0,"results":[]}, "Empty success")
    require(catalogue_response(source," ") == {"query":{"genre":None},"count":6,"results":source}, "Blank query")
    require(source == before, "Do not mutate source")
    for query, message in [(" science FICtion ","Highest rated: The Martian (8.0)"),("","Highest rated: Spirited Away (8.6)"),("western","No matching movies")]:
        result = cli("capstone.app",query+"\n")
        require(result.returncode == 0 and message in result.stdout and not result.stderr, f"CLI {query!r}: {result.stdout} {result.stderr}")
        decoder = json.JSONDecoder()
        start = result.stdout.find("{")
        require(start >= 0, "Display JSON response")
        actual, _ = decoder.raw_decode(result.stdout[start:])
        require(actual == catalogue_response(source,query), "CLI response must match helper")
    with TemporaryDirectory() as folder:
        for name, content in [("missing.json",None),("broken.json","["),("object.json","{}")]:
            path = Path(folder)/name
            if content is not None:
                path.write_text(content,encoding="utf-8")
            rejects(lambda: load_movies(path), {"missing.json":"file","broken.json":"JSON","object.json":"list"}[name])
            result = cli("capstone.app","",str(path))
            require(result.returncode == 1 and "Catalogue error:" in result.stdout and not result.stderr, f"Controlled file error for {name}")
    result = subprocess.run([sys.executable,"-c","import capstone.movie_tools; import capstone.app"],input="",text=True,capture_output=True,timeout=5)
    require(result.returncode == 0 and not result.stdout and not result.stderr, "Import must be silent")

def run_groups(groups, selected=None):
    passed = 0
    chosen = [(i, name, fn) for i, (name, fn) in enumerate(groups, 1) if selected is None or selected == i]
    for i, name, fn in chosen:
        try:
            fn()
        except Exception as error:
            print(f"FAIL {i}: {name} — {type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"PASS {i}: {name}")
    print(f"{passed}/{len(chosen)} milestones passed")
    return 0 if passed == len(chosen) else 1

if __name__ == "__main__":
    groups = [("Basics",first),("Control flow",second),("Collections",third),("Functions",fourth),("JSON",fifth),("Validation",sixth),("Catalogue",seventh)]
    selected = None
    if len(sys.argv) == 2 and sys.argv[1] in [str(i) for i in range(1,8)]:
        selected = int(sys.argv[1])
    elif len(sys.argv) != 1:
        print("Usage: python check_your_work.py [1-7]")
        raise SystemExit(2)
    raise SystemExit(run_groups(groups,selected))
