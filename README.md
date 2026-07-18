# NumChallenge

A command-line number guessing game in Python.

## How to play

```bash
python3 number_guessing_game.py
```

1. Pick the top of the range (e.g. 100) — the game picks a secret number between 1 and your number.
2. Guess the number. After each guess you're told whether you were too high or too low.
3. You only get a limited number of guesses (enough to always win with a smart strategy — think binary search!).
4. Play as many rounds as you like; the game tracks your best score for the session.

## Features

- Input validation that re-prompts instead of exiting on bad input
- Invalid or out-of-range guesses are rejected without costing you an attempt
- Guess limit scaled to the range size (⌈log₂(N)⌉ + 1)
- Replay loop with session best-score tracking
