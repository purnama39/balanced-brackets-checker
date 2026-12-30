#!/usr/bin/env python3
"""Balanced brackets checker.

For each LF-separated line of the input file, print true when every bracket
opened on that line is closed later on the same line in reverse order of
opening, else false. Only ( ) [ ] { } count; every other character is
ignored. Reads /input/<id>.in, writes /output/<id>.out.
"""
import os
import sys

OPEN = {40: 1, 91: 2, 123: 3}      # ( [ { -> nesting kind ids
CLOSE = {41: 1, 93: 2, 125: 3}     # ) ] } -> matching kind ids
KEEP = bytes(sorted({40, 41, 91, 93, 123, 125}))
DELETE = bytes(b for b in range(256) if b not in set(KEEP))


def balanced(brackets: bytes) -> bool:
    # A plain list of open kinds; closer must equal the top of the stack.
    stack = []
    for ch in brackets:
        kind = OPEN.get(ch)
        if kind is not None:
            stack.append(kind)
        else:
            kind = CLOSE.get(ch)
            if kind is None:
                continue
            if not stack or stack[-1] != kind:
                return False
            stack.pop()
    return not stack


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    ins = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not ins:
        sys.exit("no input file")
    name = ins[0]
    case_id = name[:-3]

    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    # A line ends at an LF and nowhere else. The file ends with exactly one
    # trailing LF; anything after a final LF would be an extra empty line.
    ends_nl = data.endswith(b"\n")
    lines = data.split(b"\n")
    if ends_nl:
        lines.pop()

    out = []
    for line in lines:
        out.append(b"true\n" if balanced(line.translate(None, DELETE)) else b"false\n")

    result = b"".join(out)
    out_path = os.path.join(out_dir, case_id + ".out")
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, result)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
