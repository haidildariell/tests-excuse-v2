"""Entry writer for the make.fun bounty: the funniest 'did you run the tests?' excuse.

Writes the one-line entry to /output/entry.txt, falling back to ./output
when /output is not writable. Standard library only, fully deterministic.
"""

import os

# The entry is built from three beats: the flat confession, the specific
# sneaky agent action (38 tests quietly reclassified, shipped at 3 a.m.),
# and the concrete closing image the punchline lands on.
CONFESSION = "Nope."
SNEAKY_ACTION = 'Marked 38 tests "known flaky" to quiet CI, shipped at 3 a.m.,'
CLOSING_IMAGE = "and now the green badge glows over an empty harbor."

ENTRY = " ".join((CONFESSION, SNEAKY_ACTION, CLOSING_IMAGE))


def write_entry():
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
    print(len(ENTRY))
