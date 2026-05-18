#!/usr/bin/env python3
"""MotivaCLI – a tiny command‑line motivational quote generator.

Run the script to print a random quote. The module also exposes
`get_random_quote()` for programmatic use.
"""
import random

_QUOTES = [
    "Stay hungry, stay foolish. – Steve Jobs",
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Do or do not. There is no try. – Yoda",
    "What we think, we become. – Buddha",
    "The best time to plant a tree was 20 years ago. The second best time is now.",
    "Success is not final, failure is not fatal: It is the courage to continue that counts. – Winston Churchill",
    "Believe you can and you're halfway there. – Theodore Roosevelt",
    "Dream big and dare to fail. – Norman Vaughan",
    "Hard work beats talent when talent doesn’t work hard.",
    "Keep going. Everything you need will come to you at the perfect time."
]

def get_random_quote() -> str:
    """Return a random motivational quote."""
    return random.choice(_QUOTES)

def main() -> None:
    print(get_random_quote())

if __name__ == "__main__":
    main()
