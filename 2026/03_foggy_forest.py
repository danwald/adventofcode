from dataclasses import dataclass
from utils.io import str_from_file


@dataclass(frozen=True)
class Point:
    x: int
    y: int


@dataclass(frozen=True)
class Square:
    top_left: Point
    side_len: int


@dataclass(frozen=True)
class Forest:
    data: list[str]

    @classmethod
    def read_forest(cls, in_str: str, tree="#", ground="."):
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
        return cls(ret)

    def is_tree(self, col: int, row: int, tree: str = "#") -> bool:
        try:
            return self.data[row][col] == tree
        except IndexError:
            return False

    def is_square(self, col: int, row: int, side_len: int) -> bool:
        for ci, ri in (
            (col, row),
            (col, row + side_len),
            (col + side_len, row),
            (col + side_len, row + side_len),
        ):
            if not self.is_tree(ci, ri):
                return False
        return True

    @property
    def max_side_len(self) -> int:
        return min(self.rows, self.cols)

    @property
    def rows(self) -> int:
        return len(self.data)

    @property
    def cols(self) -> int:
        return len(self.data[0])


def get_squares(col: int, row: int, forest: Forest, tree: str = "#") -> set[Square]:
    squares: set[Square] = set()
    if forest.is_tree(col, row):
        for cur_size in range(1, forest.max_side_len):
            if forest.is_square(col, row, cur_size):
                squares.add(Square(Point(col, row), cur_size))
    return squares


def main(*args, **kwargs) -> int:
    forest: Forest = Forest.read_forest(args[0])
    squares: set[Square] = set()
    for row in range(forest.rows):
        for col in range(forest.cols):
            squares.update(get_squares(col, row, forest))
    return len(squares)


# one square
if __name__ == "__main__":
    assert (
        main(
            """
#...#
.....
.....
.....
#...#
    """
        )
        == 1
    )

    assert (
        main(
            """
.#..#
.....
.....
.#..#
.....
"""
        )
        == 1
    )

assert (
    main(
        """
.....
.....
.##..
.##..
.....
    """
    )
    == 1
)


assert (
    main(
        """
#.###
.##.#
##.##
.#.#.
.##.#
    """
    )
    == 1
)
# 2 squares
assert (
    main(
        """
#..#
.##.
.##.
#..#    """
    )
    == 2
)
assert (
    main(
        """
 #...#
.....
..#.#
.....
#.#.#   """
    )
    == 2
)

assert (
    main(
        """
  #...#..
.......
..#...#
.......
#...#..
.......
..#...#  """
    )
    == 2
)

assert (
    main(
        """
  .##..
.##.#
.....
#.##.
..##.  """
    )
    == 2
)


# 5 squares
assert (
    main(
        """
#.#.#
.....
#.#.#
.....
#.#.#
    """
    )
    == 5
)
assert (
    main(
        """
    #####
#####
#####
#####
#####
    """
    )
    == 30
)

assert (result := main(str_from_file("data/03_01.data"))) == 275, result
