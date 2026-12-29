# USTC Resume LaTeX Template

**English** · [简体中文](README.zh-CN.md) · [AI Agent Skill](https://github.com/RessMatthew/USTC-Resume-LaTeX-Template/blob/main/README.md)

Edit [resume.tex](resume.tex) to make an A4 resume in Chinese, English or both. The sample includes education, publications, internships, research and skills. The USTC blue headings, optional university logo and optional portrait are built into the template.

## Compile locally

Use **XeLaTeX** with a recent TeX Live distribution. The template uses `xeCJK`, Fandol and TeX Gyre Termes. A full TeX Live installation includes the required packages and fonts. For a smaller installation, make sure `xecjk`, `fandol`, `tex-gyre`, `fontspec`, `geometry`, `titlesec`, `enumitem`, `etoolbox`, `graphics` and `xcolor` are available.

From the repository root, make a private copy before editing. Choose a new directory name for each application.

```sh
mkdir -p private
cp -R skills/ustc-resume/assets/template private/my-resume
cd private/my-resume
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error resume.tex
```

Open `resume.pdf`. Replace all sample details and the portrait before using it. If you already have the standalone template, run just the last command in the directory containing `resume.tex`.

## Use an online editor

1. Run `make template` at the repository root to create `build/ustc-resume.zip`. Alternatively, zip `resume.tex`, `cls/`, `sty/` and `image/` together from this directory.
2. Import the archive into [USTC LaTeX](https://latex.ustc.edu.cn/login) or Overleaf. Set the main file to `resume.tex` and the compiler to **XeLaTeX**.
3. Compile the sample, then edit the project. Upload only information you intend to share with that service.

## Customize the header

The two optional arguments to `\resumeHeader` are image paths. Empty brackets hide the corresponding image and free up its space. The first section follows the tallest column, including any extra contact rows.

```tex
\resumeHeader[image/logo.png][]{
  \name{Your Name}
  \contactInfo{you@example.org}{Hefei, China}{}{}
  \contactInfo{github.com/example}{example.org}{}{}
}
```

| Header | Command before the content block |
| --- | --- |
| Logo and portrait | `\resumeHeader[image/logo.png][image/identification_photo.jpeg]` |
| Logo only | `\resumeHeader[image/logo.png][]` |
| Portrait only | `\resumeHeader[][image/identification_photo.jpeg]` |
| Text only | `\resumeHeader[][]` |

Use a local JPEG, PNG or PDF in the private copy's `image/` directory. Each `\contactInfo` takes four fields. Use `{}` for unused fields. Split long links across separate rows if needed.

## Edit sections and fonts

```tex
\section{Projects}
\datedsubsection{\textbf{Search service}}{2025.04 -- 2025.08}
\begin{itemize}
  \item Reduced P95 latency by 30\% in a fixed benchmark.
\end{itemize}
```

Escape TeX characters such as `\&`, `\%`, `\_` and `\#`. [The class](cls/resume.cls) sets the margins, blue headings and header layout. [The font file](sty/ustc-fonts.sty) defines `\songti`, `\heiti`, `\kaishu` and `\fangsong`. Both `\fangsong` and Chinese text in `\ttfamily` use Fandol Fang. If a character is missing, check the log and select a font covering that character.

For page count, overflow and glyph checks, run `make check SOURCE=private/my-resume/resume.tex` from the repository root with Python 3.9+ and Poppler installed. Inspect `private/my-resume/build/page-1.png` after editing.

## Preview

![One-page USTC resume with a logo and portrait](readme_image/example.png)

Adapted from [hijiangtao/resume](https://github.com/hijiangtao/resume). The template code uses the [MIT License](../../LICENSE). The logo and sample portrait are excluded. Fonts come from your TeX distribution and retain their own licenses.
