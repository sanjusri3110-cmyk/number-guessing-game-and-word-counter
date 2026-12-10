"""
Project 02 - Number Guessing Game & Word Counter
Python 3.10+

Menu:
    1. Play the number guessing game
    2. Count words in a text file
    3. Quit

Scoring rule (guessing game):
    Start with 100 points. Every WRONG valid guess costs 10 points.
    Running out of attempts scores 0. The best score is kept for the session.
"""

import random
import string
from collections import Counter

# ---------- Game settings ----------
LOWEST = 1
HIGHEST = 100
MAX_ATTEMPTS = 7        # a binary-search strategy needs at most 7 guesses for 1-100
START_SCORE = 100
PENALTY = 10            # points lost per wrong guess

# ---------- Word counter settings ----------
DEFAULT_FILE = "sample.txt"
TOP_N = 10
# A few very common words, only hidden if the user chooses to.
STOP_WORDS = {
    "the", "and", "a", "an", "of", "to", "in", "is", "it", "that", "i",
    "was", "he", "she", "you", "for", "on", "with", "as", "at", "his",
    "her", "had", "but", "not", "be", "by", "this", "they", "were", "are",
}


# =====================================================================
# Helpers
# =====================================================================
def ask(prompt):
    """input() wrapper: returns None if the user presses Ctrl+C / Ctrl+D."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return None


def ask_yes_no(prompt):
    """Keep asking until the user answers y or n. None counts as 'no'."""
    while True:
        answer = ask(prompt)
        if answer is None:
            return False
        answer = answer.lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please type y or n.")


# =====================================================================
# Part 1: Number guessing game
# =====================================================================
def play_round():
    """Play one round. Returns the score, or None if the player quit."""
    secret = random.randint(LOWEST, HIGHEST)   # chosen ONCE per round
    attempts = 0       # number of valid guesses made
    wrong = 0          # number of wrong guesses made

    print(f"\nI'm thinking of a number between {LOWEST} and {HIGHEST}.")
    print(f"You have {MAX_ATTEMPTS} attempts. (Type 'q' to give up.)")

    while attempts < MAX_ATTEMPTS:
        remaining = MAX_ATTEMPTS - attempts
        raw = ask(f"Attempt {attempts + 1}/{MAX_ATTEMPTS} - your guess: ")

        if raw is None or raw.lower() == "q":
            print(f"You gave up. The number was {secret}.")
            return None

        # Validate: must be a whole number
        try:
            guess = int(raw)
        except ValueError:
            print("That's not a whole number. Try again (this doesn't count).")
            continue

        # Validate: must be inside the range
        if not LOWEST <= guess <= HIGHEST:
            print(f"Please guess between {LOWEST} and {HIGHEST} (this doesn't count).")
            continue

        attempts += 1

        if guess == secret:
            score = max(0, START_SCORE - PENALTY * wrong)
            print(f"Correct! You got it in {attempts} attempt(s).")
            print(f"Score: {score}")
            return score

        wrong += 1
        print("Too high!" if guess > secret else "Too low!")
        if remaining - 1 > 0:
            print(f"  {remaining - 1} attempt(s) left.")

    print(f"Out of attempts! The number was {secret}.")
    print("Score: 0")
    return 0


def number_game():
    """Play rounds until the player stops. Tracks the best score."""
    best = None
    while True:
        score = play_round()
        if score is not None and (best is None or score > best):
            best = score
        if best is not None:
            print(f"Best score this session: {best}")
        if not ask_yes_no("\nPlay again? (y/n): "):
            break
    print("Back to the main menu.")


# =====================================================================
# Part 2: Word counter
# =====================================================================
def count_words(path):
    """Read a text file and return a Counter of its words (or None on error)."""
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read().lower()
    except FileNotFoundError:
        print(f"File not found: {path}")
        print("Save a text file (e.g. from gutenberg.org) in this folder and try again.")
        return None
    except UnicodeDecodeError:
        print(f"Could not read {path} as UTF-8 text. Is it really a text file?")
        return None
    except OSError as err:  # directory, permission problem, etc.
        print(f"Could not open {path}: {err}")
        return None

    # Dashes and hyphens separate words, so turn them into spaces first
    for dash in ("-", "\u2013", "\u2014"):
        text = text.replace(dash, " ")

    # Remove ASCII punctuation plus curly quotes and ellipsis
    remove = string.punctuation + "\u2018\u2019\u201c\u201d\u2026"
    text = text.translate(str.maketrans("", "", remove))

    return Counter(text.split())


def show_counts(counts, hide_common):
    """Print totals and the top words in neat columns."""
    total = sum(counts.values())
    unique = len(counts)

    if hide_common:
        shown = Counter({w: n for w, n in counts.items() if w not in STOP_WORDS})
    else:
        shown = counts

    print(f"\nTotal words : {total}")
    print(f"Unique words: {unique}")
    label = "(common words hidden)" if hide_common else "(all words)"
    print(f"\nTop {TOP_N} words {label}")
    print(f"{'Word':<15}{'Count':>6}")
    print("-" * 21)
    for word, n in shown.most_common(TOP_N):
        print(f"{word:<15}{n:>6}")


def word_counter():
    path = ask(f"\nFile to analyse [{DEFAULT_FILE}]: ")
    if path is None:
        return
    path = path or DEFAULT_FILE

    counts = count_words(path)
    if counts is None:
        return
    if not counts:
        print(f"{path} is empty (no words found).")
        return

    print("\nNote: words like 'the' and 'and' usually dominate the results.")
    hide = ask_yes_no("Hide very common words? (y/n): ")
    show_counts(counts, hide)


# =====================================================================
# Part 3: Main menu
# =====================================================================
def main():
    print("=== Number Guessing Game & Word Counter ===")
    while True:
        print("\n1. Play the number guessing game")
        print("2. Count words in a file")
        print("3. Quit")
        choice = ask("Choose 1, 2 or 3: ")

        if choice is None or choice == "3":
            print("Goodbye!")
            break
        elif choice == "1":
            number_game()
        elif choice == "2":
            word_counter()
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
