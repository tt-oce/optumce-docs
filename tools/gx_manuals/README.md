# Regenerating the GX manuals

The source of the Features and Analysis pages is the LaTeX used to build their PDFs. Edit the manual sources and rerun the converter from the documentation repository. The generated Markdown and images can be reviewed and committed alongside the other Retype content.

## Requirements

Use Python 3.10 or later with Pandoc 3.x (including Lua filters), `pdflatex`, and Poppler’s `pdftoppm` on PATH. The TeX installation needs the packages in the Features manual’s `Preamble.tex`, including TikZ, and the `preview` package used to crop annotated figures. A machine that builds the Features PDF already has most of these dependencies. Retype is needed only to preview or build the website.

## Convert both manuals

In PowerShell, set `$manuals` to the folder containing the two manual projects. For example, with the manuals synced to the usual OneDrive location:

```powershell
$manuals = Join-Path $env:USERPROFILE 'Optum CE\Optum - Documents\KK\Manuals - GX'
python tools/generate_gx_manuals.py --manuals "$manuals"
```

The converter reads the chapter inputs in `Features/Features.tex` and `Analysis/Analysis.tex` in document order. Each chapter gets a page with a stable filename based on the LaTeX input name. Each manual gets a contents page. The print-only front matter, preambles, standalone figure previews and backup files are skipped. The Features assignment table and the Analysis notation appendix are included. The Analysis writing prompts follow the switch in `Analysis/Placeholders.tex`.

Screenshots and icons go in `optum-gx/static/features/` and `optum-gx/static/analysis/`. Annotated figures are typeset with the manual’s own TikZ source and exported as PNGs. Labels, cross-references, figure and table captions, and equation numbers are derived from the chapters on every run. The generator reports an error for missing references or graphics before updating the site.

The repository-root file `.optum-gx-manuals.json` records generated paths and their checksums. Keep it with the Markdown and static assets in the same commit. Regeneration removes obsolete, unmodified files listed in that manifest and preserves unrelated files. To compare the current output with the sources without writing to the repository:

```powershell
python tools/generate_gx_manuals.py --manuals "$manuals" --check
```

## Preview and visibility

To preview the docs locally with the Retype CLI:

```powershell
retype start optum-gx
```

Both manuals default to `visibility: hidden`. Following a deployment, share the [Features contents](https://docs.optumce.com/optum-gx/features/) or [Analysis contents](https://docs.optumce.com/optum-gx/analysis/) with reviewers. Anyone with a direct link can open a hidden page. Retype omits these pages from site navigation and search. For access restricted to a team, use an authenticated preview deployment. [Retype page visibility](https://retype.com/configuration/page/#visibility)

To list both manuals in navigation and site search when ready, regenerate with the public setting and use the same option for subsequent runs and checks:

```powershell
python tools/generate_gx_manuals.py --manuals "$manuals" --visibility public
```

The converter only updates local files. The documentation repository’s existing workflow builds and deploys the site on a push to `main`.
