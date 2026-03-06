# Bookbot

A Python command-line tool that analyzes text files and generates detailed reports on word count and character frequency. This project demonstrates core Python concepts including file I/O, data structures, and functional programming.

**This is my first [Boot.dev](https://www.boot.dev) project!**

## Overview

Bookbot reads a plain text book file and produces a comprehensive analysis report, displaying:
- Total word count in the book
- Character frequency analysis (counted and sorted by most frequent)
- Formatted text report for easy reading

## Features

- 📖 **Text File Analysis** - Process any plain text book file
- 📊 **Word Count** - Calculate total number of words in a text
- 🔤 **Character Frequency** - Count and rank alphabetic characters by usage
- 📋 **Formatted Reports** - Clean, readable output with visual separators
- 🔄 **Batch Processing** - Analyze multiple books in a single command

## Requirements

- Python 3.10 or higher

## Installation

1. Clone this repository or download the files:
```bash
git clone git@github.com:Kotsucoder/Bookbot.git
cd Bookbot
```

2. Ensure Python 3.10+ is installed:
```bash
python3.10 --version
```

## Usage

Run Bookbot with one or more text files:

```bash
./main.py <path_to_book.txt>
```

### Examples

Analyze a single book:
```bash
./main.py books/frankenstein.txt
```

Analyze multiple books at once:
```bash
./main.py books/frankenstein.txt books/mobydick.txt books/prideandprejudice.txt
```

### Sample Output

```
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found 73992 total words
--------- Character Count -------
e: 11062
t: 8949
a: 7670
o: 7420
i: 6316
n: 6084
...
============= END ===============
```

## Project Structure

```
Bookbot/
├── main.py          # Entry point and report generation
├── stats.py         # Core analysis functions
├── typeset.py       # Type definitions
├── books/           # Sample text files for analysis
│   ├── frankenstein.txt
│   ├── mobydick.txt
│   └── prideandprejudice.txt
└── README.md        # This file
```

## Module Details

### `main.py`
The main entry point that orchestrates the analysis pipeline:
- Validates command-line arguments
- Loads and processes book files
- Calls analysis functions from `stats.py`
- Formats and displays the final report

### `stats.py`
Core analysis functions:
- `get_book_text(filepath)` - Reads and returns file contents
- `count_words(contents)` - Counts total words in text
- `count_chars(contents)` - Counts character frequency (case-insensitive)
- `process_chars(chardict)` - Formats and sorts character data

### `typeset.py`
Type definitions using Python's `TypedDict`:
- `CharNum` - Data structure for character count entries

## Key Concepts Demonstrated

This project showcases:
- **File I/O** - Reading and processing text files
- **Data Structures** - Working with dictionaries and lists
- **String Processing** - Case conversion and character iteration
- **Sorting & Algorithms** - Ranking data by frequency
- **Type Hints** - Using Python's typing module for clarity
- **Functions** - Modular, single-responsibility functions
- **Error Handling** - Validating user input

## Future Enhancements

Potential improvements could include:
- Support for additional file formats (PDF, EPUB)
- Word frequency analysis
- Text export options (CSV, JSON)
- Command-line flags for filtering results
- Performance optimizations for very large files
- Web interface or GUI

## Learning Outcomes

This project was created to practice:
- Python fundamentals and best practices
- File handling and data processing
- Code organization and modularity
- Type annotations and documentation
- Command-line interface design

## License

This is a learning project from Boot.dev. Feel free to use this code for educational purposes.

## Resources

- [Boot.dev](https://www.boot.dev) - The platform where this project was created
- [Python Documentation](https://docs.python.org/3/)

---

**Created as part of the Boot.dev Python course.**
