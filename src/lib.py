from typing import Iterable
from pathlib import Path
from secrets import token_hex
from uuid import uuid5, NIL


def trim(string: str, length: int = 32) -> str:
    return string[:length] if len(string) > length else string


def cover(string: str, width: int = 24, char: str = "=") -> str:
    to_cover = width - (len(string) + 2)
    if to_cover < 0:
        return string
    left = to_cover // 2
    right = left + to_cover % 2
    return f"{left * char} {string} {right * char}"


def files(
    folder: str,
    exts: set[str] | None = None,
    ignore: set[str] = set(),
    recursive: bool = False,
) -> Iterable[Path]:
    folder_path = Path(folder)

    if not folder_path.exists():
        raise FileNotFoundError(f"{folder} is not found")

    if exts is not None and not exts:
        return iter(())

    def include(p: Path) -> bool:
        if not p.is_file():
            return False

        if any(part in ignore for part in p.parts):
            return False

        if exts is not None:
            if p.suffix[1:] not in exts:
                return False

        return True

    if recursive:
        pattern = folder_path.rglob("*")
    else:
        pattern = folder_path.glob("*")

    return (p for p in pattern if include(p))


def zero(
    folder: str = ".",
    exts: set[str] | None = None,
    ignore: set[str] = set(),
    recursive: bool = False,
    log: bool = False,
):
    def zero_path(path: Path) -> Path:
        parent = path.parent
        name = uuid5(NIL, f"xx{token_hex(0x10)}")
        ext = path.suffix.lower()
        return parent / f"{name}{ext}"

    if log:
        count = 0

    for path in files(folder, exts=exts, ignore=ignore, recursive=recursive):
        with path.open("rb") as rfile:
            data = rfile.read()

        path.unlink()

        new_path = zero_path(path)

        with new_path.open("wb") as wfile:
            wfile.write(data)

        if log:
            count += 1
            print(f"{count}: {path} -> {new_path}")

    if log:
        print(f"total: {count}")
