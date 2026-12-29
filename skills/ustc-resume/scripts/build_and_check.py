#!/usr/bin/env python3
"""Build a local resume, check the log and page count, and render every page."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

SAMPLE = Path(__file__).resolve().parents[1] / "assets" / "template" / "resume.tex"
PROBLEM = re.compile(
    r"Overfull \\[hv]box|Missing character:|LaTeX Font Warning:|"
    r"Package (?:fontspec|xeCJK) (?:Warning|Error):|"
    r"Font .*?(?:not found|cannot be found|not loadable|does not contain)"
)


def run(command, cwd):
    return subprocess.run(
        command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        encoding="utf-8", errors="replace", env={**os.environ, "LC_ALL": "C"},
    )


def build(source, output, expected):
    missing = [tool for tool in ("xelatex", "pdfinfo", "pdftoppm") if not shutil.which(tool)]
    if missing:
        raise ValueError("Missing tools: " + ", ".join(missing) + ". Install TeX Live and Poppler.")
    if source.suffix != ".tex" or not source.is_file():
        raise ValueError(f"Expected a .tex file: {source}")

    output.mkdir(parents=True, exist_ok=True)
    # Never report a previous run's pages or PDF after a failed rebuild.
    for old in output.iterdir():
        if re.fullmatch(r"resume\.(pdf|log|aux|out)|page-\d+\.png", old.name):
            old.unlink()

    log, pdf = output / "resume.log", output / "resume.pdf"
    result = run([
        "xelatex", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
        "-file-line-error", "-jobname=resume", f"-output-directory={output}",
        f"./{source.name}",
    ], source.parent)
    if result.returncode or not pdf.exists() or not log.exists():
        pdf.unlink(missing_ok=True)
        raise ValueError(f"XeLaTeX failed. See {log}\n" + "\n".join(result.stdout.splitlines()[-22:]))

    lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    problems = [f"{log}:{i}: {line}" for i, line in enumerate(lines, 1) if PROBLEM.search(line)]
    info = run(["pdfinfo", str(pdf)], output)
    match = re.search(r"^Pages:\s+(\d+)", info.stdout, re.M)
    if info.returncode or not match:
        raise ValueError(f"Cannot read the PDF page count.\n{info.stdout}")
    pages = int(match.group(1))
    if pages != expected:
        problems.append(f"Expected {expected} page(s), got {pages}.")

    # Keep previews on layout failures so a reviewer can see what needs fixing.
    preview = run(["pdftoppm", "-png", "-r", "150", str(pdf), "page"], output)
    images = [f for f in output.iterdir() if re.fullmatch(r"page-\d+\.png", f.name)]
    if preview.returncode or len(images) != pages:
        raise ValueError(f"Could not render every page.\n{preview.stdout}")
    print(f"{pdf} ({pages} page(s))\nReview the 150 dpi previews in {output}/page-*.png")
    if problems:
        raise ValueError("\n".join(problems))
    print("Page count and XeLaTeX log checks passed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, nargs="?", help="default: the bundled sample")
    parser.add_argument("--pages", type=int, default=1, help="required page count (default: 1)")
    args = parser.parse_args()
    if args.pages < 1:
        parser.error("--pages must be positive")
    source = args.source.resolve() if args.source else SAMPLE
    output = (source.parent if args.source else Path.cwd()) / "build"
    try:
        build(source, output, args.pages)
    except (OSError, ValueError) as error:
        print(f"Check failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
