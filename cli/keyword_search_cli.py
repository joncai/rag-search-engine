#!/usr/bin/env python3

import argparse
import json
import string
from nltk.stem import PorterStemmer

DATA_MOVIES_PATH = "data/movies.json"
DATA_STOP_WORDS_PATH = "data/stopwords.txt"
STEMER = PorterStemmer()

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using keywords")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            # print the search query here
            search_term = args.query
            print(f"Searching for: {search_term}")
            with open(DATA_MOVIES_PATH, "r", encoding="utf-8") as file:
                movie_catalog = json.load(file)
                movies = movie_catalog["movies"]
                match_count = 0
                for movie in movies:
                    if match_for_keyword_search(search_term, movie["title"]):
                        match_count += 1
                        print(f"{match_count}. {movie["title"]}")
                        if match_count == 5:
                            break
        case _:
            parser.print_help()

def match_for_keyword_search(keyword: str, title: str) -> bool:
    with open(DATA_STOP_WORDS_PATH, "r", encoding="utf-8") as file:
        stop_words = file.read().splitlines()
        keyword_tokens = do_stem(filter_stop_words(tokenize(keyword), stop_words))
        title_tokens = do_stem(filter_stop_words(tokenize(title), stop_words))
        for t_token in title_tokens:
            for k_token in keyword_tokens:
                if k_token in t_token:
                    return True
        return False

def do_stem(in_tokens: list[str]) -> list[str]:
    return [STEMER.stem(t) for t in in_tokens]

def filter_stop_words(in_tokens: list[str], stop_words: list[str]) -> list[str]:
    return [t for t in in_tokens if t not in stop_words]

def tokenize(in_str: str) -> list[str]:
    preprocessed = preprocess(in_str)
    raw_tokens = preprocessed.split()
    return [t for t in raw_tokens if t != ""]

def preprocess(in_str: str) -> str:
    return remove_punctuation(in_str.lower())

punc_trans_table = str.maketrans("", "", string.punctuation)

def remove_punctuation(in_str: str) -> str:
    return in_str.translate(punc_trans_table)

if __name__ == "__main__":
    main()
