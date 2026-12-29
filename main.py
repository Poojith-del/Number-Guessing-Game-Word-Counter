
# Project 02: Number Guessing Game & Word Counter
import random
import string
from collections import Counter

MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7
STARTING_SCORE = 100
POINTS_PER_WRONG_GUESS = 10

def read_guess():
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))

            if MIN_NUMBER <= guess <= MAX_NUMBER:
                return guess

            print("Please enter a number between 1 and 100.")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

def calculate_score(wrong_guesses):
    score = STARTING_SCORE - (
        wrong_guesses * POINTS_PER_WRONG_GUESS
    )
    return max(0, score)


# Create the Number Guessing Game
def play_game(best_score):

    while True:
        secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)

        attempts = 0
        wrong_guesses = 0

        print("\n===== NUMBER GUESSING GAME =====")
        print("I have selected a number between 1 and 100.")
        print("You have 7 attempts to guess it!")

        while attempts < MAX_ATTEMPTS:

            guess = read_guess()
            attempts += 1

            if guess == secret_number:
                print("\nCorrect! You guessed the number!")
                break

            elif guess > secret_number:
                print("Too high!")

            else:
                print("Too low!")

            wrong_guesses += 1
            print("Attempts remaining:", MAX_ATTEMPTS - attempts)

        else:
            print("\nYou ran out of attempts!")
            print("The secret number was:", secret_number)

        # Display attempts and score
        score = calculate_score(wrong_guesses)

        print("\nAttempts used:", attempts)
        print("Your score:", score)

        # Update the best score
        if score > best_score:
            best_score = score
            print("Congratulations! New best score:", best_score)
        else:
            print("Your best score so far:", best_score)

        # Ask whether the player wants to play again
        while True:
            replay = input(
                "\nDo you want to play again? (yes/no): "
            ).strip().lower()

            if replay in ("yes", "y"):
                break

            elif replay in ("no", "n"):
                print("Thanks for playing!")
                return best_score

            else:
                print("Please enter yes or no.")


# Create the Word Counter
def count_words(path):

    try:
        # Open and read the text file safely
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("\nFile not found:", path)
        print("Please make sure sample.txt is in your project folder.")
        return

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Split the text into individual words
    words = text.split()

    # Count word frequency
    word_counts = Counter(words)

    # Display total and unique words
    print("\n===== WORD COUNTER =====")
    print("Total words:", sum(word_counts.values()))
    print("Unique words:", len(word_counts))

    # Display the ten most common words
    print("\nTop 10 Most Common Words")
    print("-------------------------------")
    print(f"{'Word':<15}{'Count':>5}")
    print("-------------------------------")

    if not word_counts:
        print("No words found in the file.")
    else:
        for word, count in word_counts.most_common(10):
            print(f"{word:<15}{count:>5}")

def main():

    best_score = 0

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            best_score = play_game(best_score)

        elif choice == "2":
            count_words("sample.txt")

        elif choice == "3":
            print("\nThank you for using the program!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")

if __name__ == "__main__":
    main()