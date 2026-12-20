"""Birthday excuse entry: emit one fixed line, nothing fancy.

The whole job is to land a single sentence in the output file.
Keep it deterministic, keep it to the standard library, and keep
a local copy around so the result is easy to check by eye.
"""

import os


# The excuse itself. One line, well under the character cap.
EXCUSE = (
    "I remembered your birthday, but your gift got stuck in shipping, "
    "then in my closet, then in my conscience, where it's been paying "
    "rent ever since."
)

OUTPUT_PATH = "/output/entry.txt"
LOCAL_PATH = "./entry.txt"


def write_excuse(path: str) -> None:
    """Write the excuse plus a trailing newline to the given path."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


def main() -> None:
    """Try the real output location first, then the local fallback.

    The local copy is written either way: it doubles as proof the
    script ran. Only fail loudly when neither destination works.
    """
    delivered = False
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        write_excuse(OUTPUT_PATH)
        delivered = True
    except OSError:
        # No writable /output here (e.g. a plain local run); the
        # fallback below still has to succeed.
        pass

    try:
        write_excuse(LOCAL_PATH)
    except OSError:
        if not delivered:
            raise


if __name__ == "__main__":
    main()
