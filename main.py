"""Write the Monday-morning excuse line to /output/entry.txt."""

import pathlib

# One excuse, three disasters: the alarm, the keys, and the cold toast.
EXCUSE = (
    "Monday ate my alarm, hid my keys in yesterday's jeans, "
    "and now I'm locked out holding cold toast like it can testify."
)

ENTRY_NAME = "entry.txt"


def write_entry() -> None:
    # The grader reads this file as another user, so keep it world-readable.
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / ENTRY_NAME
    target.write_text(EXCUSE + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    write_entry()
