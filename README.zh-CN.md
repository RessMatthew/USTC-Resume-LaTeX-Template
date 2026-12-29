# 中科大简历 · AI Agent Skill

[English](README.md) · **简体中文** · [中文模板指南](skills/ustc-resume/assets/template/README.zh-CN.md) · [LaTeX template](skills/ustc-resume/assets/template/)

把个人经历和岗位描述交给 [`ustc-resume` Skill](skills/ustc-resume/SKILL.md)，让编程助手筛选相关经历，用 XeLaTeX 排出中科大风格的中英文简历，检查渲染效果，最后交付可编辑的 TeX 和 PDF。默认目标为一页 A4。

**想直接修改 LaTeX？** [模板指南](skills/ustc-resume/assets/template/README.zh-CN.md) 提供源文件、照片开关和在线编译步骤。

## 使用 Skill

在准备存放简历的项目中，通过 [Skills CLI](https://github.com/vercel-labs/skills) 安装。

```sh
npx skills add RessMatthew/USTC-Resume-LaTeX-Template --skill ustc-resume
```

也可以克隆仓库，直接让助手阅读 [SKILL.md](skills/ustc-resume/SKILL.md)。Skill 目录已包含模板和 [Python 脚本](skills/ustc-resume/scripts/)。

可以这样向助手描述任务。

> 使用 $ustc-resume，根据 `private/experience.md` 的经历和 `private/backend.txt` 的岗位要求制作一页中文简历。保留校徽，不放照片。只写原始经历中有依据的成果。检查渲染后的页面，再给我可编辑的 TeX 和 PDF。

助手负责筛选经历、调整表达和查看版面。本地脚本负责转义、编译，检查页数、溢出和字体告警，并以 150 dpi 渲染每一页，供你核对间距、换行和对齐。

## 在本地试跑示例

需要 Python 3.9+、**XeLaTeX** 和[模板依赖](skills/ustc-resume/assets/template/README.zh-CN.md#本地编译)，以及 Poppler 的 `pdfinfo` 和 `pdftoppm`。脚本只使用 Python 标准库。

```sh
git clone --depth 1 https://github.com/RessMatthew/USTC-Resume-LaTeX-Template.git
cd USTC-Resume-LaTeX-Template
make check
```

打开 `build/resume.pdf` 和 `build/page-1.png` 查看效果。没有 Make 时，运行 `python3 skills/ustc-resume/scripts/build_and_check.py`。

<details>
<summary>查看单页简历示例</summary>

![带校徽和可选证件照的单页简历](skills/ustc-resume/assets/template/readme_image/example.png)

</details>

## 用一份经历生成多个岗位版本

可选的 [JSON 经历库](skills/ustc-resume/assets/profile.example.json) 使用纯文本。在仓库根目录把示例复制到 `private/`，替换成自己的真实经历，再把岗位描述保存到 `private/backend.txt`。

```sh
mkdir -p private
cp -n skills/ustc-resume/assets/profile.example.json private/profile.json
# 请先编辑经历库并保存岗位描述，再继续执行。
python3 skills/ustc-resume/scripts/tailor_resume.py private/profile.json --jd private/backend.txt --variant backend
```

一条命令即可生成 `private/backend/resume.tex`，并将 PDF 和页面预览写入 `private/backend/build/`。

- **筛选经历**时保留没有标签的条目，以及 `tags` 中至少一个关键词命中岗位描述的条目。省略 `--jd` 会保留所有经历。请复核同义词与岗位相关性。
- **版本管理**使用独立目录。首次生成后可直接修改 `private/backend/resume.tex`，也可以换一个 `--variant` 生成新版本。渲染时可加 `--no-logo` 隐藏校徽，或用 `--photo private/photo.jpg` 添加照片。
- **页数检查**默认为一页。需要两页时传入 `--pages 2`。通过检查后请查看草稿目录下 `build/` 中的 PDF 和预览图。修改 TeX 后，可用 `make check SOURCE=private/backend/resume.tex` 重新检查。检查两页版本时加上 `PAGES=2`。

个人资料请放在 `private/` 内，仓库已忽略该目录。直接替换受版本控制的示例照片或修改公开模板，仍有可能把个人信息提交到仓库。

## 参与维护

运行 `make test` 执行回归测试，运行 `make template` 生成可导入在线编辑器的独立压缩包。协作说明见 [AGENTS.md](AGENTS.md)。

代码采用 [MIT 许可](LICENSE)，改编自 [hijiangtao/resume](https://github.com/hijiangtao/resume)。校徽和示例照片不在代码许可范围内。字体由 TeX 发行版提供，遵循各自的许可。
