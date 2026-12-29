# 中国科学技术大学 LaTeX 简历模板

[English](README.md) · **简体中文** · [AI Agent Skill](https://github.com/RessMatthew/USTC-Resume-LaTeX-Template/blob/main/README.zh-CN.md)

编辑 [resume.tex](resume.tex) 即可制作中文、英文或中英混排的 A4 简历。示例包含教育背景、论文发表、实习经历、科研经历和技术能力。模板保留中科大蓝色标题，校徽和证件照都可以单独隐藏。

## 本地编译

请使用 **XeLaTeX**。模板依赖 `xeCJK`、Fandol 中文字体和 TeX Gyre Termes 西文字体。近期完整版 TeX Live 已包含所需依赖。使用精简版时，请检查 `xecjk`、`fandol`、`tex-gyre`、`fontspec`、`geometry`、`titlesec`、`enumitem`、`etoolbox`、`graphics` 和 `xcolor`。

从仓库根目录复制一份到本地私有目录。不同岗位建议使用不同的目录名。

```sh
mkdir -p private
cp -R skills/ustc-resume/assets/template private/my-resume
cd private/my-resume
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error resume.tex
```

打开 `resume.pdf` 查看效果。使用前请替换全部示例信息和照片。如果已经单独下载了模板，只需在 `resume.tex` 所在目录执行最后一行。

## 在线编译

1. 在仓库根目录运行 `make template`，生成 `build/ustc-resume.zip`。也可以进入本目录，把 `resume.tex`、`cls/`、`sty/` 和 `image/` 一起压缩，确保主文件位于压缩包根目录。
2. 在 [USTC LaTeX](https://latex.ustc.edu.cn/login) 或 Overleaf 导入压缩包，将主文件设为 `resume.tex`，编译器选 **XeLaTeX**。
3. 先编译示例，再按需修改。上传前请确认愿意将相应的个人信息交给该平台。

## 调整页眉

`\resumeHeader` 的两个可选参数依次指定校徽和证件照路径。留空即可隐藏对应图片，把宽度留给联系方式。添加联系行时，正文会从最高一栏的下方开始。

```tex
\resumeHeader[image/logo.png][]{
  \name{你的姓名}
  \contactInfo{you@example.org}{安徽合肥}{}{}
  \contactInfo{github.com/example}{example.org}{}{}
}
```

| 页眉样式 | 内容块前的命令 |
| --- | --- |
| 校徽和照片 | `\resumeHeader[image/logo.png][image/identification_photo.jpeg]` |
| 只放校徽 | `\resumeHeader[image/logo.png][]` |
| 只放照片 | `\resumeHeader[][image/identification_photo.jpeg]` |
| 纯文字 | `\resumeHeader[][]` |

支持 JPEG、PNG 或 PDF 图片。请把自己的照片放在私有副本的 `image/` 下。每个 `\contactInfo` 接受四个字段，空字段填 `{}`，较长的链接可以单独放一行。

## 编辑正文与字体

```tex
\section{项目经历}
\datedsubsection{\textbf{检索服务}}{2025.04 -- 2025.08}
\begin{itemize}
  \item 在同一测试集上将 P95 延迟降低了 30\%。
\end{itemize}
```

手写 TeX 时请转义特殊字符，如 `\&`、`\%`、`\_` 和 `\#`。[类文件](cls/resume.cls) 控制页边距、蓝色标题和页眉布局。[字体配置](sty/ustc-fonts.sty) 定义了 `\songti`、`\heiti`、`\kaishu` 和 `\fangsong`。仿宋和 `\ttfamily` 下的中文都使用 Fandol 仿宋。遇到生僻字缺字时，请根据日志中的字符选择覆盖相应字形的字体。

安装 Python 3.9+ 和 Poppler 后，可在仓库根目录运行 `make check SOURCE=private/my-resume/resume.tex`，检查页数、溢出和缺字。请查看 `private/my-resume/build/page-1.png` 确认最终排版。

## 效果预览

![带校徽与证件照的单页简历](readme_image/example.png)

模板改编自 [hijiangtao/resume](https://github.com/hijiangtao/resume)，代码采用 [MIT 许可](../../LICENSE)。校徽和示例照片不在该许可范围内。字体由本地 TeX 发行版提供，遵循各自的许可。
