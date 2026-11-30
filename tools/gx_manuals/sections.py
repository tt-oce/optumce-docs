"""Discover the included chapters and resolve the manuals' printed cross-references."""

import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from .tex import group


def read_tex(path: Path) -> str:
    # A percent escaped by an odd number of backslashes is literal.
    source = path.read_text(encoding="utf-8-sig")
    return re.sub(r"(?<!\\)((?:\\\\)*)%[^\n]*", r"\1", source)


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def web_title(text: str) -> str:
    if not text.isupper():
        return text
    return " ".join(w if w in {"BC", "GX", "2D", "3D"} else
                    w.lower() if w in {"OF", "AND"} else w.title()
                    for w in text.split())


@dataclass
class Section:
    file: Path
    filename: str
    number: str
    title: str
    tex: str
    anchors: dict[str, str] = field(default_factory=dict)

    @property
    def heading(self):
        return f"{self.number} {self.title}"


def sections(manual: Path) -> list[Section]:
    master = read_tex(manual / f"{manual.name}.tex")
    body = master.split(r"\begin{document}", 1)[1].split(r"\end{document}", 1)[0]
    result = []
    appendix_start = None
    previous = 0
    for include in re.finditer(r"\\(?:input|include)\s*\{([^{}]+)\}", body):
        preceding = body[previous:include.start()]
        previous = include.end()
        if r"\appendix" in preceding:
            appendix_start = len(result)
        src = (manual / include[1]).with_suffix(".tex")
        if not src.resolve().is_relative_to(manual.resolve()):
            raise ValueError(f"Input outside manual directory: {src}")
        tex = read_tex(src)
        # The Features master introduces the appendix immediately before its table input.
        inline = re.search(r"\\section\s*\{[^{}]+\}\s*(?:\\label\{[^{}]+\})?\s*$", preceding)
        if inline:
            tex = inline[0] + "\n" + tex
        headings = re.findall(r"\\section\s*\{([^{}]+)\}", tex)
        if len(headings) != 1:
            raise ValueError(f"{src}: expected one section heading for this input")
        stem = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "-", src.stem)
        filename = slug(stem) + ".md"
        if filename == "index.md" or any(page.filename == filename for page in result):
            raise ValueError(f"Duplicate or reserved page name: {filename}")
        number = str(len(result) + 1) if appendix_start is None else chr(65 + len(result) - appendix_start)
        result.append(Section(src, filename, number, web_title(headings[0]), tex))
    if not result:
        raise ValueError(f"No chapter inputs found in {manual}")
    return result


@dataclass(frozen=True)
class Reference:
    filename: str
    kind: str
    number: str
    anchor: str


LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
HEADING = re.compile(r"\\(section|subsection|subsubsection)\s*\{([^{}]+)\}(\s*\\label\{[^{}]+\})?")
OBJECT = re.compile(r"\\begin\{(figure|table|equation|align)\}|\\captionof\{(table|figure)\}")


def index_section(page: Section, labels: dict[str, Reference]) -> None:
    counters = Counter()

    def anchor(label: str, kind: str, number: str) -> str:
        ident = slug(label)
        if label in labels or ident in page.anchors.values():
            raise ValueError(f"{page.file}: duplicate label or web anchor {label}")
        labels[label] = Reference(page.filename, kind, number, ident)
        token = f"GXMANUALANCHOR{len(page.anchors) + 1}END"
        page.anchors[token] = ident
        return "\n\n" + token + "\n\n"

    def collect(text: str, kind: str, number: str) -> str:
        return "".join(anchor(m[1], kind, number) for m in LABEL.finditer(text))

    def heading(match):
        level, title, label = match.groups()
        number = page.number
        if level == "section":
            title = page.title
        else:
            if level == "subsection":
                counters["subsubsection"] = 0
            counters[level] += 1
            number += f".{counters['subsection']}"
            if level == "subsubsection":
                number += f".{counters[level]}"
        kind = "appendix" if level == "section" and page.number.isalpha() else "section"
        return "\\" + level + "{" + number + " " + title + "}" + collect(label or "", kind, number)

    def next_number(kind):
        counters[kind] += 1
        return f"{page.number}.{counters[kind]}"

    def floating(env, body):
        if env == "align":
            # KaTeX permits one outer tag per display. Preserve each printed row number.
            rows = re.split(r"\\\\", body.strip())
            if r"\begin" in body or any(not row.strip() for row in rows):
                raise ValueError(f"{page.file}: unsupported nested or empty align row")
            return "\n\n".join(equation(row.replace("&", "")) for row in rows)
        if env == "equation":
            return equation(body)
        number = next_number(env)
        target = collect(body, env, number)
        body = LABEL.sub("", body)
        body, count = re.subn(r"\\caption\s*\{", lambda _: prefix(env, number), body)
        if count != 1:
            raise ValueError(f"{page.file}: expected one caption in {env}")
        return target + r"\begin{" + env + "}" + body + r"\end{" + env + "}"

    def equation(body):
        number = next_number("equation")
        target = collect(body, "equation", number)
        body = LABEL.sub("", body).strip()
        return target + "\\begin{equation}\n" + body + r" \tag{" + number + "}\n" + r"\end{equation}"

    def prefix(env, number):
        return r"\caption{\textbf{" + env.title() + " " + number + ".} "

    # Ordinary floats and standalone multipage table captions share LaTeX's counters.
    tex = HEADING.sub(heading, page.tex)
    parts = []
    pos = 0
    while match := OBJECT.search(tex, pos):
        parts.append(tex[pos:match.start()])
        if env := match[1]:
            end = r"\end{" + env + "}"
            close = tex.find(end, match.end())
            if close < 0:
                raise ValueError(f"{page.file}: missing {end}")
            parts.append(floating(env, tex[match.end():close]))
            pos = close + len(end)
        else:
            kind = match[2]
            caption, pos = group(tex, match.end())
            number = next_number(kind)
            label = re.match(r"\s*\\label\{([^{}]+)\}", tex[pos:])
            if label:
                parts.append(anchor(label[1], kind, number))
                pos += label.end()
            parts.append(r"\captionof{" + kind + r"}{\textbf{" + kind.title() + " " +
                         number + ".} " + caption + "}")
    page.tex = "".join(parts) + tex[pos:]
    leftover = LABEL.search(page.tex)
    if leftover:
        raise ValueError(f"{page.file}: unsupported label location for {leftover[1]}")


def resolve_refs(page: Section, labels: dict[str, Reference]) -> str:
    def replace(match):
        command, keys = match.groups()
        targets = []
        for key in keys.split(","):
            key = key.strip()
            if key not in labels:
                raise ValueError(f"{page.file}: unresolved reference {key}")
            targets.append(labels[key])

        def link(ref, text):
            path = "" if ref.filename == page.filename else ref.filename
            return r"\href{" + path + "#" + ref.anchor + "}{" + text + "}"

        def display(ref):
            return "(" + ref.number + ")" if command == "eqref" or (
                command.lower() == "cref" and ref.kind == "equation") else ref.number

        parts = []
        for i, ref in enumerate(targets):
            name = ""
            if command.lower() == "cref" and (i == 0 or targets[i-1].kind != ref.kind):
                name = ref.kind
                if i + 1 < len(targets) and targets[i+1].kind == ref.kind:
                    name += "s"
                if i == 0 and command == "Cref":
                    name = name.capitalize()
                name += " "
            parts.append(link(ref, name + display(ref)))
        if len(parts) == 1:
            return parts[0]
        return ", ".join(parts[:-1]) + " and " + parts[-1]

    return re.sub(r"\\(cref|Cref|eqref|ref)\s*\{([^{}]+)\}", replace, page.tex)
