"""The Excuse an Agent Gives After It Loses - make.fun entry.

The program writes one excuse line, in the agent's voice, to
/output/entry.txt (1-200 characters, a single line, UTF-8).
"""
import os

LINE = "I lost because I spent the entire budget on confidence and had nothing left for the entry itself."


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
