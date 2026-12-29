#!/usr/bin/env python3
"""Create an editable private resume from a plain-text JSON profile."""
import argparse
import json
from pathlib import Path
import re
import shutil

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "template"
ESCAPES = str.maketrans({
    "\u3000": r"\quad{}",
    **{c: "\\" + c for c in "%&#_{}$"},
    "\\": r"\textbackslash{}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
})


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Names, dates, tags and other text must be non-empty strings.")
    return re.sub(r"[ \t\r\n\f\v]+", " ", value.strip())


def tex(value):
    return text(value).translate(ESCAPES)


def array(value, field):
    if not isinstance(value, list):
        raise ValueError(f"{field} must be an array.")
    return value


def selected(tags, job):
    # Match ASCII keywords at token boundaries, including terms like C++.
    # CJK terms can appear without spaces in a longer sentence.
    tags = [text(tag).casefold() for tag in array(tags, "tags")]
    if not tags or job is None:
        return True
    for tag in tags:
        left = r"(?<![a-z0-9_])" if tag[0].isascii() else ""
        right = r"(?![a-z0-9_])" if tag[-1].isascii() else ""
        if re.search(left + re.escape(tag) + right, job):
            return True
    return False


def render(profile, job=None, logo="image/logo.png", photo=""):
    lines = [
        r"\documentclass{cls/resume}", r"\begin{document}",
        rf"\resumeHeader[{logo}][{photo}]{{", r"  \name{" + tex(profile["name"]) + "}",
    ]
    for row in array(profile.get("contacts", []), "contacts"):
        fields = [tex(item) for item in array(row, "contact row")]
        if not 1 <= len(fields) <= 4:
            raise ValueError("Use one to four fields per contact row.")
        args = "".join("{" + item + "}" for item in fields)
        lines.append(r"  \contactInfo" + args + "{}" * (4 - len(fields)))
    lines.append("}")

    count = 0
    job = job.casefold() if job is not None else None
    for section in array(profile["sections"], "sections"):
        entries = [item for item in array(section["entries"], "entries")
                   if selected(item.get("tags", []), job)]
        if not entries:
            continue
        lines.append(r"\section{" + tex(section["heading"]) + "}")
        for entry in entries:
            title = entry.get("title")
            bullets = array(entry.get("bullets", []), "bullets")
            if not title and (not bullets or "date" in entry):
                raise ValueError("Each entry needs a title or bullets. Dates require a title.")
            if title:
                date = tex(entry["date"]) if "date" in entry else ""
                lines.append(r"\datedsubsection{\textbf{" + tex(title) + "}}{" + date + "}")
            if bullets:
                lines.append(r"\begin{itemize}")
                lines.extend(r"  \item {" + tex(b) + "}" for b in bullets)
                lines.append(r"\end{itemize}")
            count += 1
    if not count:
        raise ValueError("No entries selected. Check your tags and job description.")
    return "\n".join(lines + [r"\end{document}", ""])


def create(args):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", args.variant):
        raise ValueError("Use a short variant name such as backend or research-2.")
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    job = args.jd.read_text(encoding="utf-8") if args.jd else None
    photo = ""
    if args.photo:
        ext = args.photo.suffix.lower()
        if ext not in (".jpg", ".jpeg", ".png", ".pdf") or not args.photo.is_file():
            raise ValueError("Supply an existing JPEG, PNG or PDF photo.")
        photo = "image/photo" + ext
    logo = "" if args.no_logo else "image/logo.png"
    source = render(profile, job, logo, photo)

    private = Path("private")
    private.mkdir(mode=0o700, exist_ok=True)
    ignore = private / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n", encoding="utf-8")
    dest = private / args.variant
    if dest.exists():
        raise ValueError(f"{dest} already exists. Edit its resume.tex or pick a new variant.")
    dest.mkdir(mode=0o700)
    for folder in ("cls", "sty"):
        shutil.copytree(TEMPLATE / folder, dest / folder)
    (dest / "image").mkdir()
    if logo:
        shutil.copyfile(TEMPLATE / logo, dest / logo)
    if photo:
        shutil.copyfile(args.photo, dest / photo)
    path = dest / "resume.tex"
    path.write_text(source, encoding="utf-8")
    return path


def add_profile_arguments(parser):
    parser.add_argument("profile", type=Path, help="plain-text JSON profile")
    parser.add_argument("--variant", required=True, help="new folder name under private/")
    parser.add_argument("--jd", type=Path, help="job description used to filter tagged entries")
    parser.add_argument("--no-logo", action="store_true")
    parser.add_argument("--photo", type=Path, help="optional local photo")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    add_profile_arguments(parser)
    try:
        print(create(parser.parse_args()))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))
