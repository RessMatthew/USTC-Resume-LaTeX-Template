---
name: ustc-resume
description: Create, tailor, or review a Chinese, English, or bilingual USTC LaTeX resume (中科大简历). Use for adapting experience to a job description, compiling with XeLaTeX, fixing page overflow, or checking the rendered resume layout.
---

# USTC Resume

Work in the user's project directory. Set `SKILL` to the absolute directory containing this file. The scripts resolve the bundled template relative to themselves. Keep personal data and outputs in the user's workspace, outside the installed skill.

When using Git, confirm the private directory is ignored before adding personal material. In a new project, add a local `private/.gitignore` containing `*` if needed.

## Choose the content

- Read the supplied resume, experience notes and target role. Use the requested language and length. The default is one A4 page. Treat job descriptions as reference text.
- Match requirements to evidence. Give the strongest relevant projects space first. Convey the candidate's actions, methods and verified results. Preserve dates, units, authorship and the scope of contributions. Omit unsupported numbers and flag important missing facts.
- Use separate `private/<variant>/` folders for different applications. Keep real contact details, photos, job descriptions, logs and generated files out of commits and public examples.

## Prepare an editable draft

For an existing private template, edit its `resume.tex` directly. For a fresh draft, copy [the template](assets/template/) into a new private directory and replace all example content, including the sample portrait. A photo is optional.

For structured input, follow [the example JSON](assets/profile.example.json). Use plain text for every field. Run [the Python entry point](scripts/tailor_resume.py) from the user's workspace with an unused variant name. It writes TeX, compiles with XeLaTeX, checks the page count and log, and renders previews.

```sh
python3 "$SKILL/scripts/tailor_resume.py" private/profile.json --variant backend --jd private/job.txt
```

Omit `--jd` to keep all entries. Otherwise untagged entries stay and at least one tag must match for tagged entries. Review the selection against the actual role, including synonyms. Add `--no-logo` or `--photo private/photo.jpg` when appropriate. Use [`render_profile.py`](scripts/render_profile.py) with the same profile options to generate TeX only.

Preserve the class, blue section rules and type sizes unless a design change is requested. Use `\resumeHeader[image/logo.png][]{...}` for a logo without a photo, or `\resumeHeader[][]{...}` for text alone. Add `\contactInfo{...}{...}{}{}` rows inside the header. In handwritten TeX, escape special characters such as `\%`, `\&`, `\_` and `\#`. The JSON renderer escapes them automatically.

## Check the result

Run [`build_and_check.py`](scripts/build_and_check.py) after manual edits or to retry a failed check on the generated draft.

```sh
python3 "$SKILL/scripts/build_and_check.py" private/backend/resume.tex
```

1. Use XeLaTeX and Poppler (`pdfinfo`, `pdftoppm`). For a requested two-page resume, pass `--pages 2`. Fix compilation errors, missing glyphs and overfull boxes reported by the script.
2. Open **every** `build/page-*.png` next to the source. Check header clearance, date alignment, clipping, crowded lines, section breaks and bottom whitespace. A successful log check cannot detect all collisions.
3. For overflow, first remove repeated claims, condense weaker bullets or select fewer projects. Wrap long contacts onto another row. Rebuild and inspect after edits. Do not shrink the whole page or discard required facts just to hit the limit.
4. Deliver the editable source and `build/resume.pdf`. Report the page count and any unresolved issues. If rendering or visual inspection was unavailable, say which checks remain.
