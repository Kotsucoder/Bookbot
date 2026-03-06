#!/usr/bin/env python3.10

from stats import get_book_text, count_words, count_chars, process_chars
from sys import argv as args
from sys import exit
from typeset import CharNum

def main():
    """
    This program's main entry point.
    """
    if len(args) < 2:
        print("Usage: main.py <path_to_book>")
        exit(1)
    for path in args[1:]:
        text = get_book_text(path)
        count = count_words(text)
        char_dict = count_chars(text)
        charset = process_chars(char_dict)
        print_report(path, count, charset)


def print_report(path: str, count: int, charset: list[CharNum]):
    """
    Prints the final report based on the path given by the end user, the total number of words, and the count of each alphabetic character.
    """
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words")
    print("--------- Character Count -------")
    for charset_token in charset:
        if charset_token["char"].isalpha():
            print(f"{charset_token['char']}: {charset_token['num']}")
    print("============= END ===============")


if __name__ == "__main__":
    main()