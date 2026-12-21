from dataclasses import dataclass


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

    @property
    def is_tree(col: int, row: int, tree="#") -> bool:
        try:
            return self.data[row][col] == tree
        except IndexError:
            return False

    @property
    def is_square(self, row: int, col: int, side_len: int) -> bool:
        for ri, ci in (
            (row, col),
            (0, col + side_len),
            (row + side_len, 0),
            (row + side_len, col + side_len),
        ):
            if not self.is_tree(ri, ci):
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


def get_squares(x: int, y: int, forest: list[str], tree="#") -> list[Square] | None:
    if not forest.is_tree(x, y):
        return None
    for cur_size in range(forest.max_side_len, 1):
        if forest.is_square(x, y, cur_size):

        
    return None


def clean_squares(squares: list[Square]) -> list[Square]:
    ret = []
    for square in squares:
        if square and square not in ret:
            ret.append(square)
    return ret


def main(*args, **kwargs) -> bool:
    forest = Forest.read_forest(args[0])
    squares: list[Square] = []
    for row in range(forest.rows):
        for col in range(forest.cols):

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
