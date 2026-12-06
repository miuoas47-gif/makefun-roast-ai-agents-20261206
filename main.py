"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: a single-sentence
roast of overhyped AI agents, 150 characters, inside the 1-160 gate.
"""

import os

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"

ROAST = (
    "Every AI agent now calls itself autonomous, yet somehow still needs a "
    "human to read its error message, approve its plan, and explain what "
    "it just did."
)


def main() -> None:
    output_dir = os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, OUTPUT_FILENAME), "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
