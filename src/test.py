from re import search
from pathlib import Path
from warnings import deprecated


def has_tag(file: Path, tag: str) -> bool:
    with open(file, "r", encoding="utf-8") as f:
        for line in f.readlines():
            if search(f"#\\s*{tag}!", line):
                return True
    return False


@deprecated("use 'has_tag(.., \"skip\")' instead")
def read_skip(file: Path) -> bool:
    return has_tag(file, "skip")


def read_out(file: Path) -> list[str]:
    out: list[str] = []
    with open(file, "r", encoding="utf-8") as f:
        for line in f.readlines():
            if match := search(r"#\s*out:(.+)", line):
                out.append(match.group(1).strip())
    return out


def check_out(out: str, expect: list[str]) -> str:
    outs = out.splitlines()
    if outs != expect:
        if len(outs) != len(expect):
            return f"expected {len(expect)} lines (got {len(outs)})"
        for i, line in enumerate(outs):
            if line != expect[i]:
                return f"expected '{expect[i]}' (got '{line}')"
    return ""


def read_err(file: Path) -> str:
    with open(file, "r", encoding="utf-8") as f:
        for line in f.readlines():
            if match := search(r"#\s*err:(.+)", line):
                return match.group(1).strip()
    return ""


def check_err(err: str, expect: str) -> str:
    out = err.splitlines()[0]
    if expect != "..." and expect not in out:
        return f"expected '{expect}' (got '{out}')"
    return ""
