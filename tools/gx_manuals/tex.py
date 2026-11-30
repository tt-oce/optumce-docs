"""Shared helpers for the source manuals' braced LaTeX arguments."""

import re


def group(text, start):
    """Read one balanced TeX argument, including nested macros and escaped braces."""
    while start < len(text) and text[start].isspace():
        start += 1
    if text[start:start + 1] != "{":
        raise ValueError(f"Expected a LaTeX argument near {text[start:start + 60]!r}")
    depth = 1
    pos = start + 1
    while pos < len(text):
        char = text[pos]
        if char == "\\":
            pos += 2
            continue
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1:pos], pos + 1
        pos += 1
    raise ValueError(f"Unclosed LaTeX argument near {text[start:start + 60]!r}")


def replace_command(text, name, nargs, render):
    """Replace calls to a macro, respecting braced arguments such as math in captions."""
    pattern = re.compile(r"\\" + name + r"\b(?=\s*\{)")
    pieces = []
    pos = 0
    while match := pattern.search(text, pos):
        pieces.append(text[pos:match.start()])
        pos = match.end()
        args = []
        for _ in range(nargs):
            value, pos = group(text, pos)
            args.append(value)
        pieces.append(render(*args))
    pieces.append(text[pos:])
    return "".join(pieces)
