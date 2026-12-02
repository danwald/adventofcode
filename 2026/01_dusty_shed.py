from collections import Counter
from operator import mul, itemgetter
from functools import reduce


def main(*args, **kwargs) -> int:
    most_common = Counter(int(n) for n in args[0].split()).most_common(3)
    return reduce(mul, (itemgetter(0)(item) for item in most_common))


if __name__ == "__main__":
    assert (
        main("57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76") == 186276
    )
