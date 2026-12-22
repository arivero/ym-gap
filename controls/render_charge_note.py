#!/usr/bin/env python3
"""A4 reading copies of the charge notes. Requires Pandoc and pdfLaTeX."""

from datetime import datetime, timezone
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
# Keep ordinary stems relative to ym-gap. Companion calculations live next
# to their controls and use the owning repository for every relative link.
COMPANIONS = {
    "dualsm": ("master", "papers"),
    "qcdstring": ("main", "outputs/2025-where-the-flux-lives"),
}
PREAMBLE = r"""
\documentclass[11pt,a4paper]{article}
\usepackage[margin=23mm,top=24mm,bottom=24mm,headheight=14pt]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,tgheros,amsmath,amssymb,mathtools,microtype}
\usepackage{xcolor,needspace,fancyhdr,titlesec,parskip,enumitem}
\usepackage{longtable,booktabs,array,calc}
\usepackage{hyperref,bookmark}
\providecommand{\lt}{<}\providecommand{\gt}{>}
\definecolor{ink}{HTML}{1C3042}
\definecolor{teal}{HTML}{096260}
\definecolor{stone}{HTML}{B0C7CA}
\hypersetup{colorlinks,linkcolor=ink,urlcolor=teal,bookmarksopen=true,
  pdftitle={@TITLE@},pdfauthor={@AUTHOR@}}
\setcounter{secnumdepth}{-1}
\setlength{\emergencystretch}{2em}
\setlength{\parskip}{5pt plus 1pt minus .8pt}
\widowpenalty=9000\clubpenalty=9000\displaywidowpenalty=9000
\raggedbottom
\newcommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\setlist{leftmargin=1.6em}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\sffamily\color{ink}YM-GAP\enspace/\enspace RESEARCH NOTE}
\fancyhead[R]{\small\sffamily\color{teal}@DATE@}
\fancyfoot[L]{\small\sffamily\color{teal}\href{@LINK@}{arivero/ym-gap}}
\fancyfoot[R]{\small\sffamily\color{ink}\thepage}
\renewcommand{\headrule}{\color{stone}\hrule width \headwidth height .4pt}
\titleformat{\section}{\needspace{6\baselineskip}\sffamily\bfseries\color{ink}\Large}{}{0pt}{}
\titleformat{\subsection}{\needspace{5\baselineskip}\sffamily\bfseries\color{teal}\large}{}{0pt}{}
\titlespacing*{\section}{0pt}{14pt}{6pt}
\titlespacing*{\subsection}{0pt}{9pt}{4pt}
\begin{document}
{\sffamily\bfseries\color{ink}\fontsize{23}{27}\selectfont\raggedright @TITLE@\par}
"""


def render(name):
    if "/" in name:
        project, name = name.split("/", 1)
        branch, directory = COMPANIONS[project]
        root = ROOT.parent / project
    else:
        project, branch, directory, root = "ym-gap", "main", "notes", ROOT
    web = f"https://github.com/arivero/{project}/blob/{branch}/"
    src = root / directory / (name + ".md")
    title, text = src.read_text().split("\n\n", 1)
    assert title.startswith("# ")
    title = title[2:]
    text = text.replace(f"[PDF]({name}.pdf)", f"[Manuscript]({name}.md)")
    latex = subprocess.check_output(
        ["pandoc", "-f", "markdown", "-t", "latex", "--shift-heading-level-by=-1"],
        input=text, text=True)

    def external(m):
        url = m[1]
        if url.startswith(("https://", "http://", r"\#")):
            return m[0]
        dest = (src.parent / url).resolve().relative_to(root)
        return r"\href{" + web + dest.as_posix() + "}"

    body = re.sub(r"\\href\{([^}]+)\}", external, latex)
    byline = re.search(r"\*\*(?:Research note · )?([^·*]+) · [^*]*\*\*", text.split("\n\n", 1)[0])
    author = byline[1].strip() if byline else "Codex"
    # The first date of the opening paragraph; notes without one keep the date of the first series.
    dated = re.search(r"\b\d{1,2} [A-Z][a-z]+ 20\d\d\b", text.split("\n\n", 1)[0])
    date = dated[0] if dated else "16 December 2026"
    epoch = int(datetime.strptime(date, "%d %B %Y").replace(tzinfo=timezone.utc).timestamp())
    source = (PREAMBLE.replace("YM-GAP", project.upper())
              .replace("arivero/ym-gap", "arivero/"+project)
              .replace("@TITLE@", title).replace("@AUTHOR@", author)
              .replace("@DATE@", date.upper())
              .replace("@LINK@", web+src.relative_to(root).as_posix())
              + body + "\n" + r"\end{document}" + "\n")
    env = dict(os.environ, SOURCE_DATE_EPOCH=str(epoch), FORCE_SOURCE_DATE="1", TZ="UTC")
    with tempfile.TemporaryDirectory() as work:
        path = Path(work) / (name+".tex")
        path.write_text(source)
        for _ in range(3):
            run = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                 "-no-shell-escape", path.name], cwd=work, env=env,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            if run.returncode:
                raise RuntimeError(run.stdout[-2400:])
        log = path.with_suffix(".log").read_text()
        for line in log.splitlines():
            if "Overfull" in line or "Missing character" in line:
                hit = re.search(r"lines? (\d+)", line)
                n = int(hit[1]) if hit else 0
                print('\n'.join(source.splitlines()[max(n-7, 0):n+2]))
                raise RuntimeError(line)
            if "Warning:" in line and "epstopdf" not in line:
                print(line)
        shutil.copyfile(path.with_suffix(".pdf"), src.with_suffix(".pdf"))
        print(re.search("Output written on .*", log).group(0))


if __name__ == "__main__":
    for stem in sys.argv[1:]:
        render(stem)
