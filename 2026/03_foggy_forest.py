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


def get_squares(x: int, y: int, forest: list[str]) -> Square | None:
    return None


def clean_squares(squares: list[Square]) -> list[Square]:
    ret = []
    for square in squares:
        if square and square not in ret:
            ret.append(square)
    return ret


def main(*args, **kwargs) -> bool:
    forest = get_forest(args[0])
    squares: list[Square] = []
    for row in range(len(forest)):
        for col in range(len(forest[row])):
            squares.append(get_squares(col, row, forest))
        squares = clean_squares(squares)
        print(len(squares))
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
