"""Three formative homework groups; run from the repository root."""
import copy
from check_your_work import movies, require, rejects, cli, run_groups
from homework.homework_starter import search_titles, check_guess

def matching():
    source = movies()
    before = copy.deepcopy(source)
    require(search_titles(source,"moon","1") == {"query":"moon","count":1,"results":[source[5]]}, "Filter before limiting")
    require(search_titles(source," ARR ","5") == {"query":"ARR","count":1,"results":[source[0]]}, "Trim and ignore case")
    require(search_titles(source,"zzz","5") == {"query":"zzz","count":0,"results":[]}, "Empty success")
    require(check_guess(source[5]," MOON ") is True, "Normalised exact guess")
    require(check_guess(source[5],"moo") is False and check_guess(source[5],"") is False, "Partial/blank guesses do not win")
    require(source == before, "Preserve source")

def limiting():
    source = movies()
    require(search_titles(source,"","2") == {"query":"","count":2,"results":source[:2]}, "Blank and limit")
    require(search_titles(source,"","1")["results"] == source[:1], "Lower endpoint")
    require(search_titles(source,"","20")["results"] == source, "Upper endpoint")

def rejection_and_game():
    source = movies()
    for text in ["0","21"]:
        rejects(lambda: search_titles(source,"",text), "1 to 20")
    rejects(lambda: search_titles(source,"","five"), "whole number")
    good = cli("homework.homework_starter","moon\n1\n MOON \n")
    require(good.returncode == 0 and "2009" in good.stdout and "Duncan Jones" in good.stdout and "Correct!" in good.stdout and "The movie was:" not in good.stdout and not good.stderr, "Correct guess ends round")
    bad = cli("homework.homework_starter","moon\n1\nmoo\nwrong\n\n")
    require(bad.returncode == 0 and bad.stdout.count("Incorrect") == 3 and "The movie was: Moon" in bad.stdout and not bad.stderr, "Three wrong guesses reveal title")
    invalid = cli("homework.homework_starter","moon\nfive\n")
    require(invalid.returncode == 1 and "whole number" in invalid.stdout.casefold() and not invalid.stderr, "Invalid limit stops game")
    empty = cli("homework.homework_starter","zzz\n5\n")
    require(empty.returncode == 0 and "No matching movies" in empty.stdout and not empty.stderr, "Empty candidate list")

if __name__ == "__main__":
    raise SystemExit(run_groups([("Matching and guesses",matching),("Limiting",limiting),("Rejection and game",rejection_and_game)]))
