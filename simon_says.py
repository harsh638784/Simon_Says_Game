# simon_says.py
# Simple terminal Simon Says style game
# Run: python simon_says.py

import random
import time
import os
import sys

# Config
COLORS = ["Red", "Green", "Blue", "Yellow"]
SHORT_KEYS = ["R", "G", "B", "Y"]  # keys user types (case-insensitive)
DISPLAY_TIME = 0.8   # seconds each item stays on screen
PAUSE_BETWEEN = 0.4  # pause between items

def clear_screen():
    # Works for Windows and Unix-like terminals
    os.system('cls' if os.name == 'nt' else 'clear')

def show_message(msg, pause=1.2):
    clear_screen()
    print(msg)
    time.sleep(pause)
    clear_screen()

def show_sequence(sequence):
    """
    Display the sequence to the player (one item at a time).
    """
    clear_screen()
    print("Watch the sequence...")
    time.sleep(0.8)
    for item in sequence:
        clear_screen()
        print(f"  >>>  {item}  <<<")
        time.sleep(DISPLAY_TIME)
        clear_screen()
        time.sleep(PAUSE_BETWEEN)
    # small pause before prompting
    time.sleep(0.3)

def get_player_input(expected_length):
    """
    Prompt the player to enter the sequence.
    They should type keys like: R G B Y  (space separated) or RGBY (no spaces).
    Returns a list of normalized strings, e.g. ["Red","Green"]
    """
    prompt = (
        "Now repeat the sequence.\n"
        f"Type the letters for colors (R G B Y). You may use spaces or no spaces.\n"
        f"For example: R G B  or RGB\n"
        f"Enter: "
    )
    raw = input(prompt).strip().upper().replace(",", " ")
    # allow both "R G B" and "RGB"
    if " " in raw:
        tokens = [t for t in raw.split() if t]
    else:
        tokens = list(raw)
    # map tokens to full color names; invalid tokens become None
    mapped = []
    for t in tokens:
        if t in SHORT_KEYS:
            mapped.append(COLORS[SHORT_KEYS.index(t)])
        else:
            mapped.append(None)
    # pad or trim to expected length
    if len(mapped) > expected_length:
        mapped = mapped[:expected_length]
    return mapped

def play_game():
    sequence = []
    round_num = 0

    print("Welcome to Simon Says (terminal edition)!")
    print("Repeat the sequence of colors. It gets longer each round.")
    print("Colors: R=Red, G=Green, B=Blue, Y=Yellow")
    print("Press Enter to start...")
    input()

    while True:
        # add a new random color to sequence
        sequence.append(random.choice(COLORS))
        round_num += 1

        # show round number
        show_message(f"Round {round_num}", pause=0.9)

        # display sequence
        show_sequence(sequence)

        # get player's attempt
        attempt = get_player_input(len(sequence))

        # validate
        correct = True
        if len(attempt) != len(sequence):
            correct = False
        else:
            for got, expected in zip(attempt, sequence):
                if got != expected:
                    correct = False
                    break

        if correct:
            show_message("Correct! Next round...", pause=0.8)
            continue
        else:
            show_message("Wrong!", pause=0.8)
            print("Expected:", " ".join(sequence))
            print("You entered:", " ".join([a if a is not None else "?" for a in attempt]))
            print(f"Game over — you reached Round {round_num}.")
            # Ask for retry
            again = input("Play again? (y/n): ").strip().lower()
            if again.startswith("y"):
                sequence = []
                round_num = 0
                show_message("Restarting...", pause=0.6)
                continue
            else:
                print("Thanks for playing! Goodbye 👋")
                break

if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print("\nInterrupted. Bye!")
        sys.exit(0)
