from typeset import CharNum


def get_book_text(filepath: str) -> str:
    """
    Returns the contents of the text file at the given filepath.
    """
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents


def count_words(contents: str) -> int:
    """
    Returns the number of words in a given string.
    """
    word_count = len(contents.split())
    return word_count


def count_chars(contents: str) -> dict[str, int]:
    """
    Returns a dictionary containing the count of every character in a given string.
    """
    char_count: dict[str, int] = {}
    for char in contents:
        working_char = char.lower()
        if working_char in char_count:
            char_count[working_char] += 1
        else:
            char_count[working_char] = 1
    return char_count


def sort_on(items: CharNum) -> int:
    return items["num"]


def process_chars(chardict: dict[str, int]) -> list[CharNum]:
    """
    Formats a dictionary of counted characters into a sorted list of character counts for easy handling.
    """
    char_list = []
    for char, count in chardict.items():
        format: CharNum = {"char": char, "num": count}
        char_list.append(format)
    char_list.sort(key=sort_on, reverse=True)
    return char_list