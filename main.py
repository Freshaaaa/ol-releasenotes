"""One-liner entry: Release Notes From Real Life.

Why it fits the judge brief: flat changelog voice, concrete moment (phone check to stranger's comment section), funniest phrase last, no explaining. Revised: the punchline "stranger's comment section" now closes the line — the version bump is the joke, not the setup.
"""
import os

LINE = "v3.0: Removed the feature where checking my phone 'for one second' resurfaced me forty minutes later in a stranger's comment section."

assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} outside gate 1..160"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
