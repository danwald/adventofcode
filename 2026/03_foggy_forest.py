from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int
    y: int


@dataclass(frozen=True)
class Square:
    points: list[Point]

    def _post_init(self):
        if len(self.points) != 4:
            raise ValueError(f"A square has 4 points not {len(self.points)}")
        for p1 in self.points:
            for p2 in self.points:
                if p1 == p2:
                    continue
                if p1.x != p2.x or p1.y != p2.y:
                    raise ValueError(
                        f"Your points {p1}, {p2} arent aligned to be a square"
                    )
        self.points.sort()


def get_forest(in_str: str) -> list[str]:
    ret: list[str] = []
    buf = ""
    for ch in in_str:
        match ch:
            case "#" | ".":
                buf += ch
            case _:
                if buf:
                    ret.append(buf[:])
                    buf = ""
    return ret


def main(*args, **kwargs) -> bool:
    print(get_forest(args[0]))
    return True


# one square
if __name__ == "__main__":
    assert main(
        """
#...#
.....
.....
.....
#...#
    """
    )

    assert main(
        """
.#..#
.....
.....
.#..#
.....
"""
    )

assert main(
    """
.....
.....
.##..
.##..
.....
    """
)


assert main(
    """
#.###
.##.#
##.##
.#.#.
.##.#
    """
)
# 2 squares
assert main(
    """
#..#
.##.
.##.
#..#    """
)
assert main(
    """
 #...#
.....
..#.#
.....
#.#.#   """
)

assert main(
    """
  #...#..
.......
..#...#
.......
#...#..
.......
..#...#  """
)

assert main(
    """
  .##..
.##.#
.....
#.##.
..##.  """
)


# 5 squares
assert main(
    """
#.#.#
.....
#.#.#
.....
#.#.#
    """
)  # 30 squares
assert main(
    """
    #####
#####
#####
#####
#####
    """
)
