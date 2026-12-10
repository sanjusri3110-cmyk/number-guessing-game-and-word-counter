# Number Guessing Game & Word Counter

A beginner Python project (InternCircle, Project 02) that combines two small terminal tools in one program:

1. **Number Guessing Game**: guess a secret number with an attempt counter and a score.
2. **Word Counter**: read a text file and report its most common words.

## Requirements

- Python 3.10 or newer
- No extra packages (uses only `random`, `string`, and `collections` from the standard library)

## Files

| File | Purpose |
|------|---------|
| `project2.py` | The full program (menu, game, word counter) |
| `sample.txt` | A short sample text for testing the word counter |

## How to run

```bash
python project2.py
```

You will see a menu:

```
1. Play the number guessing game
2. Count words in a file
3. Quit
```

## Part 1: Guessing game

- The computer picks a number from **1 to 100** using `random.randint` (once per round).
- You have **7 attempts** (enough to always win by halving the range each time).
- After each guess you are told **Too high**, **Too low**, or **Correct**.
- Invalid input (letters, empty input, numbers outside 1-100) is rejected and does **not** use up an attempt.
- Type `q` to give up on a round.
- After each round you can play again. The **best score** of the session is shown.

### Scoring rule

Start with **100 points** and lose **10 points for every wrong guess**. Winning on the 1st guess scores 100; winning on the 7th scores 40. Running out of attempts scores **0**.

### Sample game

```
I'm thinking of a number between 1 and 100.
You have 7 attempts. (Type 'q' to give up.)
Attempt 1/7 - your guess: abc
That's not a whole number. Try again (this doesn't count).
Attempt 1/7 - your guess: 50
Too high!
  6 attempt(s) left.
Attempt 2/7 - your guess: 25
Too high!
  5 attempt(s) left.
Attempt 3/7 - your guess: 12
Too low!
  4 attempt(s) left.
Attempt 4/7 - your guess: 18
Correct! You got it in 4 attempt(s).
Score: 70
```

## Part 2: Word counter

- Asks for a file name (press Enter to use `sample.txt`).
- Opens the file with a `with` block and `encoding="utf-8"`.
- Converts text to lower case, treats hyphens and dashes as word separators, removes punctuation, then counts words with `collections.Counter`.
- Prints the **total words**, **unique words**, and the **top 10 words** in aligned columns.
- Handles a missing file, an empty file, and non-text files with friendly messages instead of crashing.

### Note about common words

Words like **the** and **and** dominate the results in almost any text, which hides the more interesting words. The program offers an option to hide a small list of very common words (stop words) so the top 10 is more meaningful.

### Sample word-count run

```
Total words : 44
Unique words: 25

Top 10 words (all words)
Word            Count
---------------------
the                 9
fox                 4
and                 3
is                  3
ran                 2
dog                 2
stop                2
farmer              2
across              1
field               1
```

## Testing checklist

- [x] Invalid guesses (letters, blank, 0, 101) do not crash the game
- [x] Attempts and score are shown at the end of a round
- [x] Word counter ignores case and punctuation
- [x] Missing file shows a friendly message
- [x] Empty file shows a friendly message
- [x] Menu switches between both tools and quits cleanly
- [x] Edge cases tested: guess 1, guess 100, empty file

## What I learned

- Using the `random` module (`randint`) and picking the number only once
- Counting with `collections.Counter` (a dictionary subclass)
- Reading files safely with `with` and handling `FileNotFoundError`
- Sorting results by frequency with `most_common`
