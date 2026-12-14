"""Write one funny excuse for oversleeping to entry.txt."""

import os

EXCUSE = (
    "I set three alarms, then dreamed I heroically disarmed all three "
    "like bombs, so real me stayed safely asleep."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    primary_path = os.path.join(output_dir, "entry.txt")
    try:
        with open(primary_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(EXCUSE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
