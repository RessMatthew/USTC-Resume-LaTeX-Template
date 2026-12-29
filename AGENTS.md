# Working on USTC Resume

For a personal resume, read [the skill](skills/ustc-resume/SKILL.md). Keep the candidate's source, job descriptions, photos, TeX, PDFs and previews under `private/<variant>/` or in their chosen private workspace. Keep real data out of tracked examples, commits and public issue comments.

For changes to the project itself:

- The installable unit is `skills/ustc-resume/`. Keep its scripts and template usable when copied outside this repository.
- Edit the sample in `skills/ustc-resume/assets/template/resume.tex`, shared layout in `cls/resume.cls`, and fonts in `sty/ustc-fonts.sty` relative to that template. Build with XeLaTeX.
- Run `make test` and `make check`. For layout changes, inspect `build/page-1.png` and refresh the public preview from the synthetic sample only. Check the header with and without a photo.
- Keep both English READMEs and their Chinese versions aligned. Check staged paths before publishing.
