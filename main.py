"""Write a deterministic Planet Earth v2.0 patch note."""

from pathlib import Path


ENTRY = "Fixed: Mosquito bites now include an unsubscribe link. The itch is sold separately. (Known issue: the unsubscribe link itches.)"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))
    output.chmod(0o644)


if __name__ == "__main__":
    main()
