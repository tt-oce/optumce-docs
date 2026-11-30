"""Regenerate the Features and Analysis manuals for the Optum GX Retype site."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
from tempfile import NamedTemporaryFile, TemporaryDirectory

from gx_manuals.assets import Assets
from gx_manuals.markdown import convert_section
from gx_manuals.sections import index_section, read_tex, resolve_refs, sections
from gx_manuals.tex import replace_command


MANUALS = ("Features", "Analysis")
DEFAULT_SITE = Path(__file__).resolve().parents[1] / "optum-gx"


def write_text(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8", newline="\n")


def frontmatter(label, visibility, order=None):
    lines = ["---", "label: " + json.dumps(label, ensure_ascii=False), f"visibility: {visibility}"]
    if order is not None:
        lines.append(f"order: {order}")
    return "\n".join([*lines, "---", ""])


def visible_source(manual_dir, tex):
    if r"\writingplaceholder" not in tex:
        return tex
    # The manual's final active switch also governs its review pages.
    switches = re.findall(r"\\showplaceholders(true|false)\b", read_tex(manual_dir / "Placeholders.tex"))
    if not switches or switches[-1] == "true":
        return tex
    return replace_command(tex, "writingplaceholder", 1, lambda _: "")


def render_manual(manual_dir, output, visibility):
    name = manual_dir.name
    folder = output / name
    pages = sections(manual_dir)
    labels = {}
    for page in pages:
        page.tex = visible_source(manual_dir, page.tex)
        index_section(page, labels)
    assets = Assets(manual_dir, output / "static" / name.lower(), "/static/" + name.lower() + "/")
    for index, page in enumerate(pages):
        try:
            tex = assets.prepare(resolve_refs(page, labels))
            body = convert_section(tex, page.heading)
            for token, anchor in page.anchors.items():
                if body.count(token) != 1:
                    raise ValueError(f"Expected exactly one anchor for {anchor}")
                # Retype registers native heading IDs and fenced div IDs in its link checker.
                body, attached = re.subn(r"^(#{2,6} [^\n]+)\n\n" + token + "$",
                                         r"\1 {#" + anchor + "}", body, flags=re.M)
                if not attached:
                    body = body.replace(token, "::: {#" + anchor + "}\n:::")
            if not re.search(r"^# " + re.escape(page.heading) + r"\s*$", body, re.M):
                raise ValueError(f"Missing section heading {page.heading}")
        except (ValueError, RuntimeError) as exc:
            raise ValueError(f"{page.file}: {exc}") from exc
        contents = f"[{name} contents](index.md)"
        header = frontmatter(page.heading, visibility, -index)
        write_text(folder / page.filename, f"{header}\n{body.strip()}\n\n---\n\n{contents}")
    assets.finish()
    links = "\n".join(f"- [{p.heading}]({p.filename})" for p in pages)
    write_text(folder / "index.md", f"{frontmatter(name, visibility)}\n# {name}\n\n{links}")
    print(f"{name}: {len(pages)} sections", flush=True)


def fingerprint(path):
    data = path.read_bytes()
    if path.suffix in {".md", ".yml", ".json"}:
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def managed_target(site, relative):
    path = site / relative
    allowed = [site / name for name in MANUALS] + [site / "static" / name.lower() for name in MANUALS]
    resolved = path.resolve()
    if path != resolved or not any(root in resolved.parents for root in allowed):
        raise ValueError(f"Unexpected generated path: {relative}")
    return path


def copy_atomic(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, delete=False) as tmp:
        temporary = Path(tmp.name)
    try:
        shutil.copyfile(source, temporary)
        os.replace(temporary, target)
    finally:
        temporary.unlink(missing_ok=True)


def synchronize(output, site, check):
    # Keep unrelated files, and retire only previously generated, unmodified outputs.
    # Retype copies JSON inside the input directory into the public website.
    manifest = site.parent / f".{site.name}-manuals.json"
    previous = json.loads(manifest.read_text("utf-8")) if manifest.exists() else {}
    current = {p.relative_to(output).as_posix(): fingerprint(p)
               for p in sorted(output.rglob("*")) if p.is_file()}
    changes, obsolete = [], []
    for key in sorted(previous.keys() | current.keys()):
        target = managed_target(site, key)
        actual = fingerprint(target) if target.exists() else None
        if actual == current.get(key):
            continue
        if actual is not None and key not in previous:
            raise ValueError(f"Generated path conflicts with an existing file: {target}")
        if key in current:
            changes.append(key)
        elif actual != previous[key]:
            raise ValueError(f"Previously generated file was edited after removal from the manual: {target}")
        else:
            obsolete.append(key)
    write_text(output / manifest.name, json.dumps(current, indent=2, sort_keys=True))
    changed_manifest = not manifest.exists() or fingerprint(manifest) != fingerprint(output / manifest.name)
    if check:
        for key in changes + obsolete + ([manifest.name] if changed_manifest else []):
            print(f"Out of date: {key}")
        return not (changes or obsolete or changed_manifest)
    for key in changes:
        copy_atomic(output / key, site / key)
    for key in obsolete:
        (site / key).unlink()
    if changed_manifest:
        copy_atomic(output / manifest.name, manifest)
    print(f"Updated {len(changes)} files, removed {len(obsolete)} obsolete files.")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manuals", type=Path, required=True,
                        help="Manuals directory containing Features/Features.tex and Analysis/Analysis.tex")
    parser.add_argument("--site", type=Path, default=DEFAULT_SITE, help="Retype input directory (default: optum-gx)")
    parser.add_argument("--visibility", choices=("hidden", "public"), default="hidden",
                        help="Visibility of both manuals (default: hidden)")
    parser.add_argument("--check", action="store_true", help="Compare the generated output without updating the site")
    args = parser.parse_args()
    try:
        with TemporaryDirectory(prefix="gx-manuals-") as stage:
            output = Path(stage)
            for name in MANUALS:
                render_manual(args.manuals.resolve() / name, output, args.visibility)
            success = synchronize(output, args.site.resolve(), args.check)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f"Conversion failed: {exc}\n")
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
