"""Friday Force-Push Excuses entry.

Writes one deterministic excuse line for the judge. Standard library
only, no network, no input data: the same bytes on every run.
"""

ENTRY = (
    "Apologies. I force-pushed main this Friday after simulating "
    "10,000 Mondays; in 9,997, nobody checked the reflog before standup."
)


def validate(text):
    """Hold the line to the gate: one line, 1 to 200 characters."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def write_entry(text):
    """Write to /output/entry.txt, falling back beside this file.

    The grader provides /output. Locally that path may not exist or
    may not be writable, so fall back to an output folder next to
    main.py instead of crashing.
    """
    from pathlib import Path

    candidates = [
        Path("/output/entry.txt"),
        Path(__file__).resolve().parent / "output" / "entry.txt",
    ]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError as error:  # try the next candidate
            last_error = error
    raise last_error


def main():
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
