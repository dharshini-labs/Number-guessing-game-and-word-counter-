import random
import os
import re
from collections import Counter


# ==================== NUMBER GUESSING GAME ====================

def number_guessing_game():

    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)
    attempts = 0

    print("I have selected a number between 1 and 100.")
    print("Try to guess the number!")

    while True:

        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try a higher number.")

            elif guess > secret_number:
                print("Too high! Try a lower number.")

            else:
                print("\nCongratulations! You guessed the number.")

                print(f"Number of attempts: {attempts}")

                score = max(0, 100 - (attempts - 1) * 10)

                print(f"Your score: {score}")

                break

        except ValueError:
            print("Invalid input! Please enter a number.")


# ==================== WORD COUNTER ====================

def word_counter():

    print("\n===== WORD COUNTER =====")

    filename = input("Enter the text file name: ").strip()

    if not filename:
        print("File name cannot be empty.")
        return

    if not os.path.isfile(filename):
        print("File not found! Please check the file name.")
        return

    try:

        with open(filename, "r", encoding="utf-8") as file:

            text = file.read()

        # Count words
        words = re.findall(r"\b[\w']+\b", text)

        # Count sentences
        sentences = re.findall(r"[.!?]+", text)

        # Count characters
        characters = len(text)

        # Count characters excluding spaces
        characters_without_spaces = len(
            text.replace(" ", "").replace("\n", "")
        )

        # Calculate word frequency
        word_frequency = Counter(
            word.lower() for word in words
        )

        print("\n========== TEXT ANALYSIS ==========")

        print(f"Total words: {len(words)}")

        print(f"Total sentences: {len(sentences)}")

        print(f"Total characters: {characters}")

        print(
            f"Characters without spaces: "
            f"{characters_without_spaces}"
        )

        print("\nMost frequently used words:")

        if word_frequency:

            for word, count in word_frequency.most_common(5):

                print(f"{word}: {count}")

        else:
            print("No words found in the file.")

    except UnicodeDecodeError:
        print("Unable to read the file. Please use a UTF-8 text file.")

    except OSError:
        print("An error occurred while reading the file.")


# ==================== MAIN MENU ====================

def main():

    print("\n======================================")
    print("    NUMBER GUESSING GAME")
    print("          & WORD COUNTER")
    print("======================================")

    while True:

        print("\n--------------- MAIN MENU ---------------")

        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            number_guessing_game()

        elif choice == "2":

            word_counter()

        elif choice == "3":

            print("\nThank you for using the program!")

            break

        else:

            print("Invalid choice! Please select 1, 2, or 3.")


# ==================== PROGRAM EXECUTION ====================

if __name__ == "__main__":

    main()