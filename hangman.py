# ============================================================
#  CodeAlpha Internship — Task 1: Hangman Game
#  Author  : RESEARCH DIVER
#  Company : CodeAlpha
# ============================================================

import random

# ── Hangman ASCII art (0 = safe, 6 = dead) ──────────────────
HANGMAN_STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
]

# ── Word list ────────────────────────────────────────────────
WORDS = ["python", "rocket", "jungle", "bridge", "planet"]

def get_display_word(word: str, guessed: set) -> str:
    """Return word with unguessed letters replaced by underscores."""
    return " ".join(ch if ch in guessed else "_" for ch in word)

def play_hangman():
    word        = random.choice(WORDS)
    guessed     = set()
    wrong       = 0
    max_wrong   = 6

    print("\n" + "="*40)
    print("   Welcome to HANGMAN — CodeAlpha")
    print("="*40)
    print(f"The word has {len(word)} letters. You have {max_wrong} wrong guesses allowed.\n")

    while wrong < max_wrong:
        print(HANGMAN_STAGES[wrong])
        display = get_display_word(word, guessed)
        print(f"Word  : {display}")
        print(f"Wrong guesses  : {sorted(guessed - set(word))}  ({wrong}/{max_wrong})")
        print(f"Correct letters: {sorted(guessed & set(word))}\n")

        # Check win
        if "_" not in display:
            print("🎉  Congratulations! You guessed the word:", word.upper())
            break

        # Get input
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️  Please enter a single alphabetic letter.\n")
            continue
        if guess in guessed:
            print(f"⚠️  You already guessed '{guess}'. Try another.\n")
            continue

        guessed.add(guess)

        if guess in word:
            print(f"✅  Good guess! '{guess}' is in the word.\n")
        else:
            wrong += 1
            print(f"❌  '{guess}' is NOT in the word.\n")
    else:
        print(HANGMAN_STAGES[wrong])
        print(f"💀  Game Over! The word was: {word.upper()}")

    play_again = input("\nPlay again? (y/n): ").strip().lower()
    if play_again == "y":
        play_hangman()
    else:
        print("\nThanks for playing! — CodeAlpha\n")

if __name__ == "__main__":
    play_hangman()
