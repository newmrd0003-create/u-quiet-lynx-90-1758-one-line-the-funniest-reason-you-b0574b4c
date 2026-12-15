"""One-line excuse entry for make.fun: writes entry.txt to the output dir."""

import os

ENTRY = "Sorry I'm late — a spider held me hostage in the shower to negotiate rent."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
