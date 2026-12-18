from itertools import cycle
from utils.io import str_from_file

from dataclasses import dataclass
from collections import Counter


@dataclass
class LongestResult:
    program: str
    distance: int


def way(seq="roygbv"):
    return cycle(seq)


def go_till(way, point) -> int:
    count = 0
    while next(way) != point:
        count += 1
    return count + 1  # get the last move which exits the loop


def furtherest(dd: dict[str, str], program, start: str = "r") -> LongestResult:
    program_counts = Counter(program)
    cur = start
    result = LongestResult("", 0)
    while len(result.program) != len(program):
        cur_count = program_counts[cur]
        result.program = "".join(result.program, cur * cur_count)
        result.distance += cur_count
    return result


def main(way, program: str, **kwargs) -> int:
    moves, _ = (
        0,
        # move to first position)
        next(way),
    )
    for nxt in program:
        moves += go_till(way, nxt)
    return moves


def dist_dict(way) -> dict[str, str]:
    d = {}
    while (cur := next(way)) not in d:
        k = cur
        val = [k]
        while (cur := next(way)) != k:
            val.append(cur)
        d[k] = "".join(val)
    return d


if __name__ == "__main__":
    assert main(way(), "roygbv") == 11
    assert main(way(), "vbgyor") == 30
    assert main(way(), "vvvvvv") == 35
    assert main(way(), str_from_file("data/02_02.data")) == 3568
    dd = dist_dict(way())
    print(dd)
