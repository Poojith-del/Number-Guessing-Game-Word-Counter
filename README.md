# Number Guessing Game & Word Counter

## About the Project
This is a beginner-friendly Python project that combines two interactive tools in one command-line application:

1. **Number Guessing Game:** A game where the player guesses a randomly generated number between 1 and 100.
2. **Word Counter:** A tool that reads a text file and displays the most frequently used words.

## Features

### Number Guessing Game
- Random number generation using Python's random module.
- Seven attempts to guess the secret number.
- Hints such as "Too high" and "Too low".
- Input validation.
- Score calculation.
- Replay option and best score tracking.

### Word Counter
- Reads text from `sample.txt`.
- Counts total and unique words.
- Ignores uppercase and lowercase differences.
- Removes punctuation.
- Displays the top 10 most frequent words.
- Handles missing files with a helpful message.

## Scoring System
- Starting score: 100 points.
- Points deducted for every incorrect valid guess: 10.
- Maximum attempts: 7.
- Final score = 100 - (10 × incorrect guesses), with a minimum score of 0.
- The best score is maintained during the current program session.

## Technologies Used
- Python 3.13
- Visual Studio Code
- random
- string
- collections.Counter

## Python Concepts Practised
- Functions
- While loops
- Conditional statements
- Random number generation
- Dictionaries and word counting
- File handling
- Exception handling
- String manipulation

## Project Structure

```text
Number-Guessing-Game-Word-Counter/
│
├── main.py
├── sample.txt
├── README.md
└── .gitignore
```

## How to Run

1. Install Python 3 or newer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run:

```bash
python main.py
```

## Main Menu

```text
===== MAIN MENU =====

1. Play Number Guessing Game
2. Count Words in a File
3. Quit
```

## Project Purpose
This project was developed to practise Python programming fundamentals, random number generation, loops, file handling and text processing.

## Author
Python Programming Learner
