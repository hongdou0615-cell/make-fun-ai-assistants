"""Write the one-line entry for the AI assistants bounty.

The program creates the output directory when needed and saves the chosen
sentence, followed by one newline, as UTF-8 text.
"""

from pathlib import Path


ENTRY = (
    "My AI assistant remembers everything I said, except the one thing "
    "I asked it to remember — then apologizes in bullet points."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
