from collections import Counter
from operator import mul, itemgetter
from functools import reduce
from utils.io import tuple_from_file


def main(input: str) -> int:
    most_common = Counter(int(n) for n in input.split()).most_common(3)
    return reduce(mul, (itemgetter(0)(item) for item in most_common))


if __name__ == "__main__":
    assert (
        main("57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76") == 186276
    )
    assert main(tuple_from_file("data/01_01.data")) == 182499840
