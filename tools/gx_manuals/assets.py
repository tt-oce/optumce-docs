"""Prepare the screenshots and inline toolbar icons used by the GX manuals."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from .tex import group

IMAGE_TYPES = (".png", ".jpg", ".jpeg", ".svg", ".webp")
GRAPHIC = re.compile(r"\\includegraphics(?:\s*\[[^]]*])?\s*\{([^{}]+)}")
OVERLAY = re.compile(r"\\(featuregraphic|input)\s*\{([^{}]+)}")


def _remove_status_definition(tex):
    """The macro is defined in GeneralInformation.tex and used in Stages.tex."""
    match = re.search(r"\\newcommand\s*\{\\analysisstatusitem}\s*\[2]", tex)
    if match:
        _, end = group(tex, match.end())
        return tex[:match.start()] + tex[end:]
    return tex


class Assets:
    def __init__(self, manual_dir: Path, asset_output: Path, url_prefix: str):
        self.manual_dir = manual_dir.resolve()
        self.static = next((p for p in self.manual_dir.iterdir() if p.name.lower() == "static" and p.is_dir()), None)
        if self.static is None:
            raise FileNotFoundError(f"Missing static asset directory in {self.manual_dir}")
        self.output = asset_output
        self.prefix = url_prefix.rstrip("/")
        self.overlays = {}
        self.origins = {}

    def _source(self, name, suffixes):
        path = Path(name)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError(f"Expected a manual-relative asset name, got {name!r}")
        # Analysis.tex declares \graphicspath{{Static/}}, while some chapters
        # explicitly use lowercase static/. Resolve both on case-sensitive hosts.
        if path.parts[0].lower() == "static":
            candidates = [self.static.joinpath(*path.parts[1:])]
        else:
            candidates = [self.manual_dir / path, self.static / path]
        for candidate in candidates:
            for suffix in suffixes:
                file = candidate if path.suffix else candidate.with_suffix(suffix)
                if file.suffix.lower() == suffix and file.is_file():
                    return file
        raise FileNotFoundError(f"{self.manual_dir.name}: missing or unsupported asset {name!r}")

    def _destination(self, source, suffix, command=""):
        parent = self.static if source.is_relative_to(self.static) else self.manual_dir
        parts = source.relative_to(parent).with_suffix(suffix).parts
        dest = Path(*(re.sub(r"[^a-z0-9.]+", "-", part.lower()).strip("-") for part in parts))
        origin = (source, command)
        if self.origins.setdefault(dest, origin) != origin:
            raise ValueError(f"Two different graphics would produce {dest}")
        return dest

    def _image(self, name, icon=False):
        source = self._source(name, IMAGE_TYPES)
        dest = self._destination(source, source.suffix.lower())
        target = self.output / dest
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        options = "[width=18px]" if icon else ""
        return rf"\includegraphics{options}{{{self.prefix}/{dest.as_posix()}}}"

    def _overlay(self, match):
        command, name = match.groups()
        if command == "input" and not Path(name).stem.endswith("_annotated"):
            return match[0]
        source = self._source(name, (".tex",))
        dest = self._destination(source, ".png", command)
        path = source.relative_to(self.manual_dir).as_posix()
        self.overlays[dest] = rf"\{command}{{{path}}}"
        return rf"\includegraphics{{{self.prefix}/{dest.as_posix()}}}"

    def prepare(self, tex: str) -> str:
        """Rewrite the graphics in a chapter after its TeX comments are removed."""
        tex = _remove_status_definition(tex)
        tex = GRAPHIC.sub(lambda m: self._image(m[1]), tex)
        tex = OVERLAY.sub(self._overlay, tex)
        tex = tex.replace("{featurelist}", "{itemize}")

        def feature_item(match):
            names = [n for n in match.groups() if n]
            icons = [self._image(f"static/icons/{n}.png", icon=True) for n in names]
            return r"\item " + " ".join(icons) + " "

        tex = re.sub(r"\\featureloaditem\s*\{([^{}]+)}\s*\{([^{}]+)}", feature_item, tex)
        tex = re.sub(r"\\featureitem\s*\{([^{}]+)}", feature_item, tex)

        def status_item(match):
            return r"\item " + self._image(f"analysis_{match[1]}.png", icon=True) + " "

        return re.sub(r"\\analysisstatusitem\s*\{([^{}]+)}", status_item, tex)

    def finish(self):
        """Typeset each TikZ figure in its original context, one cropped page per image."""
        if not self.overlays:
            return
        with tempfile.TemporaryDirectory(prefix="gx-figures-") as tmp:
            work = Path(tmp)
            figures = [r"\begin{preview}" + cmd + r"\end{preview}" for cmd in self.overlays.values()]
            (work / "figures.tex").write_text("\n".join([
                r"\input{Preamble}", r"\usepackage[active,tightpage]{preview}",
                r"\setlength\PreviewBorder{0pt}", r"\begin{document}", *figures,
                r"\end{document}", "",
            ]), encoding="utf-8")
            env = os.environ.copy()
            env["TEXINPUTS"] = self.manual_dir.as_posix() + os.pathsep + env.get("TEXINPUTS", "")
            commands = [
                ["pdflatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode", "figures.tex"],
                ["pdftoppm", "-png", "-scale-to", "1920", "figures.pdf", "figure"],
            ]
            for args in commands:
                try:
                    subprocess.run(args, cwd=work, env=env, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, check=True)
                except FileNotFoundError as error:
                    raise RuntimeError(f"{args[0]} is required to render annotated figures.") from error
                except subprocess.CalledProcessError as error:
                    detail = error.stdout.decode(errors="replace")[-2400:]
                    raise RuntimeError(f"{args[0]} failed to render annotated figures:\n{detail}") from error
            pages = sorted(work.glob("figure-*.png"), key=lambda p: int(p.stem.split("-")[-1]))
            if len(pages) != len(self.overlays):
                raise ValueError(f"Expected {len(self.overlays)} figure pages, rendered {len(pages)}")
            for dest, page in zip(self.overlays, pages):
                target = self.output / dest
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(page, target)
