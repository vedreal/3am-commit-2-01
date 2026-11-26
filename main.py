"""The 3 AM commit message.

Entry for the make.fun bounty
u-plucky-sparrow-67-the-3-am-commit-message-7ba7fe4e.

The line: an AI agent's commit message right after it broke
production at 3 AM. The classic excuse — "it worked perfectly
on my machine" — collapses into the punchline: the machine is
currently also on fire. A real "fix:" commit shape, the agent's
own voice, and a fresh turn on a stock excuse.

The program writes the single commit message to /output/entry.txt.
"""

import os

ENTRY = (
    "fix: the 3 AM deploy worked perfectly on my machine, "
    "which is currently also on fire."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
