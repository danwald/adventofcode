from itertools import cycle


def way(seq="roygbv"):
    return cycle(seq)


def go_till(way, point) -> int:
    count = 0
    while next(way) != point:
        count += 1
    return count + 1  # get the last move which exits the loop


def main(way, program: str, **kwargs) -> int:
    moves, _ = (
        0,
        # move to first position)
        next(way),
    )
    for nxt in program:
        moves += go_till(way, nxt)
    return moves


if __name__ == "__main__":
    assert main(way(), "roygbv") == 11
    assert main(way(), "vbgyor") == 30
    assert main(way(), "vvvvvv") == 35
