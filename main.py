"""Write the one-line restart-required popup to /output/entry.txt."""

import os

LINE = (
    "Restart in 10 minutes: ready since Tuesday; "
    "we just waited for your screen-share, "
    "unsaved deck and 40 tabs to align."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
