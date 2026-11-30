"""Translate the GX manuals' print layouts into Retype Markdown with Pandoc."""

import re
import subprocess
from pathlib import Path

from .tex import group, replace_command


def table_rows(text):
    """Read cell and row separators outside braced arguments."""
    rows = []
    row = []
    cell = []
    depth = 0
    for token in re.findall(r"\\\\\*?|\\(?:[A-Za-z]+|.)|[{}&]|[^\\{}&]+", text, re.S):
        if depth == 0 and token == "&":
            row.append("".join(cell).strip())
            cell = []
        elif depth == 0 and token.startswith(r"\\"):
            row.append("".join(cell).strip())
            rows.append(row)
            row, cell = [], []
        else:
            depth += (token == "{") - (token == "}")
            cell.append(token)
    if depth != 0:
        raise ValueError("Unbalanced braces in table")
    if row or "".join(cell).strip():
        rows.append([*row, "".join(cell).strip()])
    return rows


def expand_cell(cell):
    if cell.startswith(r"\multicolumn"):
        width, end = group(cell, len(r"\multicolumn"))
        _, end = group(cell, end)
        label, end = group(cell, end)
        if cell[end:].strip() or int(width) < 1:
            raise ValueError(f"Unsupported multicolumn cell {cell!r}")
        return [label] * int(width)
    return [cell]


def normalise_table(match):
    # Pandoc cannot read the GX p-column widths, repeated page furniture and
    # nested spanning headers together. Give it a version without print layout.
    _, pos = group(match[2], 0)
    body = match[2][pos:]
    body = replace_command(body, "shortstack", 1, lambda cell: cell.replace(r"\\", " "))
    body = replace_command(body, "GXshape", 1, lambda cell: cell)
    body = re.sub(r"\\GXyes\b", "GXMANUALYES", body)
    body = re.sub(r"\\GXno\b", "GXMANUALNO", body)
    body = re.sub(r"\\(?:addlinespace(?:\[[^\]]*\])?|cmidrule(?:\([^)]*\))?\{[^}]+\}|toprule\b|bottomrule\b)", "", body)

    if r"\endfirsthead" in body:
        header, repeated = body.split(r"\endfirsthead", 1)
        for marker in (r"\endlastfoot", r"\endfoot", r"\endhead"):
            if marker in repeated:
                body = header + repeated.split(marker, 1)[1]
                break
        else:
            raise ValueError("Unterminated repeated longtable header")
    if r"\midrule" in body:
        header, body = body.split(r"\midrule", 1)
        heads = table_rows(header)
        rows = table_rows(body)
    else:
        rows = table_rows(body.replace(r"\hline", " "))
        heads, rows = rows[:1], rows[1:]
    if not heads:
        raise ValueError("Expected a table header")
    head_grid = [[name.strip() for cell in row for name in expand_cell(cell)] for row in heads]
    ncols = len(head_grid[0])
    if any(len(row) != ncols for row in head_grid):
        raise ValueError(f"Inconsistent table header widths: {head_grid}")
    # Preserve each level of a shared heading in its corresponding mobile/desktop column.
    header = []
    for levels in zip(*head_grid):
        text = " ".join(value for value in levels if value)
        text = replace_command(text, "textbf", 1, lambda value: value)
        header.append(re.sub(r"(?<=-)\s+(?=\w)", "", text))
    out = [r"\begin{tabular}{" + "l" * ncols + "}", r"\toprule", " & ".join(header) + r" \\", r"\midrule"]
    for row in rows:
        # GXgroup starts a new category in the Feature Overview, immediately
        # followed by its first data cell in the same input row.
        if row[0].startswith(r"\GXgroup"):
            name, end = group(row[0], len(r"\GXgroup"))
            out.append(r"\textbf{" + name + "} " + " & " * (ncols - 1) + r"\\")
            row[0] = row[0][end:].strip()
        if len(row) != ncols:
            raise ValueError(f"Expected {ncols} table cells, got {len(row)} near {row[0]!r}")
        out.append(" & ".join(row) + r" \\")
    out.extend([r"\bottomrule", r"\end{tabular}"])
    return "\n\n" + "\n".join(out) + "\n\n"


def caption(text):
    return "\n\nGXMANUALCAPTIONOPEN\n\n" + text + "\n\nGXMANUALCAPTIONCLOSE\n\n"


def convert_section(tex: str, title: str) -> str:
    """Convert one numbered section with resolved cross-references and image paths."""
    tex = re.sub(r"\\begin\{(tabular|longtable)\}(.*?)\\end\{\1\}", normalise_table, tex, flags=re.S)
    tex = replace_command(tex, "captionof", 2, lambda kind, value: caption(value))
    tex = replace_command(tex, "caption", 1, caption)
    tex = replace_command(tex, "setlength", 2, lambda *_: "")
    tex = replace_command(tex, "captionsetup", 1, lambda _: "")
    tex = replace_command(tex, "fontsize", 2, lambda *_: "")
    tex = re.sub(r"\\(?:begin\{(?:table|figure)\}(?:\[[^\]]*\])?|end\{(?:table|figure|minipage)\}|begin\{minipage\}\{[^}]*\})", "\n\n", tex)
    tex = re.sub(r"\\(?:begingroup|endgroup|selectfont|centering|footnotesize|small|newpage|clearpage|pagebreak|FloatBarrier|smallskip|medskip|noindent)\b", " ", tex)
    tex = re.sub(r"\\begin\{equation\*?\}(.*?)\\end\{equation\*?\}", lambda m: "\n\n\\[\n" + m[1].strip() + "\n\\]\n\n", tex, flags=re.S)
    tex = re.sub(r"\\subsectionnon\b", lambda _: r"\subsection*", tex)
    tex = replace_command(tex, "writingplaceholder", 1, lambda value: r"\textit{[To be written: " + value.strip() + "]}")
    cmd = ["pandoc", "--from=latex+raw_tex", "--to=commonmark+pipe_tables+tex_math_dollars",
           "--wrap=none", "--lua-filter", str(Path(__file__).with_name("retype.lua")), "--fail-if-warnings"]
    try:
        result = subprocess.run(cmd, input=tex, encoding="utf-8", capture_output=True)
    except FileNotFoundError as error:
        raise RuntimeError("Install Pandoc and make pandoc available on PATH.") from error
    if result.returncode:
        raise ValueError(f"Could not convert {title}: {result.stderr.strip()}")
    markdown = result.stdout.replace("GXMANUALCAPTIONOPEN\n\n", ":::custom-caption\n")
    markdown = markdown.replace("\n\nGXMANUALCAPTIONCLOSE", "\n:::")
    # The site's negative caption margin overlaps screenshots, table notes and
    # headings in these manuals. Scope the spacing to generated captions.
    spacing = 'style="margin-top:0.4rem"'
    # Retype uses the image's Markdown alt text as a second visible caption.
    # Name each screenshot with its existing, richly formatted caption instead.
    def name_figure(match):
        ident = "figure-caption-" + match[2].replace(".", "-")
        return f'{match[1]}{{role="img" aria-labelledby="{ident}"}}\n\n:::custom-caption {{#{ident} {spacing}}}'

    markdown = re.sub(r"(?m)^(!\[\]\([^\n]+\))\n\n:::custom-caption(?=\n\*\*Figure ([\w.-]+)\.\*\*)", name_figure, markdown)
    markdown = markdown.replace(":::custom-caption\n", f":::custom-caption {{{spacing}}}\n")
    for token, mark, name, color in (("GXMANUALYES", "✓", "Yes", "#24865d"), ("GXMANUALNO", "×", "No", "#cf5252")):
        symbol = f'<span role="img" aria-label="{name}" style="color:{color}">{mark}</span>'
        markdown = markdown.replace(token, symbol)
    return markdown.strip() + "\n"
