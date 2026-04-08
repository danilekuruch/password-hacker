import itertools
from pathlib import Path


def load_logins(path: Path):

    with open(path) as f:
        for line in f:
            word = line.strip()

            for combo in itertools.product(*[(c.lower(), c.upper()) for c in word]):
                yield "".join(combo)
