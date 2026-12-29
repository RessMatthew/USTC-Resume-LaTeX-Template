# USTC Resume · AI Agent Skill

**English** · [简体中文](README.zh-CN.md) · [LaTeX template](skills/ustc-resume/assets/template/) · [中文模板指南](skills/ustc-resume/assets/template/README.zh-CN.md)

Turn your notes and a job description into an editable, one-page resume in the University of Science and Technology of China (USTC) style. The [`ustc-resume` skill](skills/ustc-resume/SKILL.md) helps a coding agent select relevant experience, typeset Chinese and English with XeLaTeX, and review the rendered PDF.

**Prefer editing LaTeX by hand?** Open the [template guide](skills/ustc-resume/assets/template/README.md) for the source, photo options and online editor instructions.

## Use the skill

Install it in the project where you keep your resume with the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add RessMatthew/USTC-Resume-LaTeX-Template --skill ustc-resume
```

You can also clone this repository and ask your agent to read [SKILL.md](skills/ustc-resume/SKILL.md) directly. The skill folder includes the template and its [Python scripts](skills/ustc-resume/scripts/).

Give your agent a request like this one.

> Use $ustc-resume to tailor my notes in `private/experience.md` to `private/backend.txt`. Write one page in Chinese. Keep the USTC logo and omit the photo. Use only results supported by my notes. Check the rendered page, then give me the editable TeX and PDF.

The agent chooses what to emphasize and checks the visual result. The local scripts handle escaping, compilation, page counts, overflow and font diagnostics. They also render a 150 dpi PNG of every page so you can check spacing, wrapping and alignment.

## Try the sample locally

Use Python 3.9+, **XeLaTeX** with [the template packages](skills/ustc-resume/assets/template/README.md#compile-locally), and Poppler (`pdfinfo` and `pdftoppm`). The scripts use only the Python standard library.

```sh
git clone --depth 1 https://github.com/RessMatthew/USTC-Resume-LaTeX-Template.git
cd USTC-Resume-LaTeX-Template
make check
```

Open `build/resume.pdf` and `build/page-1.png`. Without Make, run `python3 skills/ustc-resume/scripts/build_and_check.py`.

## Keep one profile for several roles

The optional [JSON profile](skills/ustc-resume/assets/profile.example.json) stores plain text. From the repository root, copy it into `private/`, replace the examples with your own facts, and save the job description as `private/backend.txt`.

```sh
mkdir -p private
cp -n skills/ustc-resume/assets/profile.example.json private/profile.json
# Edit the profile and save the job description before continuing.
python3 skills/ustc-resume/scripts/tailor_resume.py private/profile.json --jd private/backend.txt --variant backend
```

The command writes `private/backend/resume.tex` and builds the PDF and page previews in `private/backend/build/`.

- **Selection** keeps untagged entries and entries with a matching keyword in `tags`. Omit `--jd` to include everything. Review the matches for synonyms and relevance.
- **Variants** use separate directories. Edit `private/backend/resume.tex` or choose a new `--variant` for another draft. Add `--no-logo` or `--photo private/photo.jpg` to the render command as needed.
- **Checks** expect one page by default. Pass `--pages 2` for a two-page target. Inspect the PDF and previews in the draft's `build/` directory even when checks pass. After editing the TeX, run `make check SOURCE=private/backend/resume.tex`. Add `PAGES=2` to recheck a two-page draft.

Keep personal files under `private/`. This repository ignores that directory. Replacing a tracked sample photo or editing the public template directly can still expose your data in a commit.

## Contribute

Run `make test` for the regression tests and `make template` for a standalone archive for online editors. See [AGENTS.md](AGENTS.md) for repository conventions.

The code is [MIT licensed](LICENSE) and builds on [hijiangtao/resume](https://github.com/hijiangtao/resume). The USTC logo and sample portrait are excluded from the code license. Fonts are provided by the TeX distribution under their respective licenses.

## Preview

This one-page English sample uses fictional details. [View the editable LaTeX source](skills/ustc-resume/assets/template/resume.en.tex).

![English USTC resume with an optional portrait and sections for education, publications, internships, research, and skills](skills/ustc-resume/assets/template/readme_image/example.en.png)
