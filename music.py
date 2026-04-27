import time
import sys

RED = '\033[91m'
YELLOW = '\033[93m'
RESET = '\033[0m'

def print_lyrics():
    lyrics = [
        "Hum pyar karne wale",
        "Duniya se na darne wale..",
        "Pyar karne walon ko",
        "Yeh duniya kyun jalati hai?"
    ]

    for i, line in enumerate(lyrics):
        color = RED if i % 2 == 0 else YELLOW

        for char in line:
            sys.stdout.write(color + char + RESET)
            sys.stdout.flush()
            time.sleep(0.05)

        print()
        time.sleep(0.8)

print_lyrics()