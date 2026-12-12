"""Write the one-line restart-required popup to /output/entry.txt.

The honest popup confesses the timing: autosave runs every ten
minutes, the last save was nine minutes ago, and the system knew.
One plain-text line, 109 characters, no trailing newline.
"""

import os

# The sting is last on purpose: the numbers set the trap, then the
# system confesses it counted them before interrupting.
LINE = (
    "Restart required: your work autosaves every 10 minutes. "
    "The last save was 9 minutes ago. We did the math too."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
