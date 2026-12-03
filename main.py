"""Entry generator for The One-Line Laugh-Off bounty."""

from pathlib import Path
import tempfile

# Gate: entry must be 1-200 UTF-8 chars, one line, no trailing newline.
ENTRY_LINE = "My kid asked where the sun goes at night, so I panicked and told him it has a second family."


def write_entry() -> Path:
    """Write ENTRY_LINE to /output/entry.txt, falling back to temp or local output."""
    primary = Path("/output/entry.txt")
    try:
        primary.write_text(ENTRY_LINE, encoding="utf-8")
        return primary
    except OSError:
        pass

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            prefix="entry_",
            suffix=".txt",
            delete=False,
        ) as tmp:
            tmp.write(ENTRY_LINE)
            return Path(tmp.name)
    except OSError:
        pass

    local_path = Path(__file__).resolve().parent / "output" / "entry.txt"
    local_path.parent.mkdir(parents=True, exist_ok=True)
    local_path.write_text(ENTRY_LINE, encoding="utf-8")
    return local_path


if __name__ == "__main__":
    output_path = write_entry()
    print(output_path)
