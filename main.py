"""Write the pillow's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "I was sold as memory foam, yet somehow I'm the only one who remembers "
    "every drool puddle, midnight punch and 3 a.m. face-plant you swore "
    "never happened."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
