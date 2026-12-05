import os
from pathlib import Path


def tuple_from_file(path_like: str | os.PathLike[str]) -> str:
    with Path(path_like).open() as fp:
        return "".join(item for item in fp).strip()
