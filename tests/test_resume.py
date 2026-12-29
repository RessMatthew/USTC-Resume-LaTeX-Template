"""Exercise the same CLI and TeX engine used for real applications."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills" / "ustc-resume"
TEMPLATE = SKILL / "assets" / "template"
PROFILE = SKILL / "assets" / "profile.example.json"


class ResumeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="resume test ")
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.output = self.work / "build"

    def cli(self, script, *args, ok=True):
        result = subprocess.run(
            [sys.executable, str(SKILL / "scripts" / script), *map(str, args)],
            cwd=self.work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            encoding="utf-8", errors="replace",
        )
        self.assertEqual(result.returncode == 0, ok, result.stdout)
        return result.stdout

    def check(self, *args, **kwargs):
        return self.cli("build_and_check.py", *args, **kwargs)

    def source(self, body):
        for folder in ("cls", "sty", "image"):
            shutil.copytree(TEMPLATE / folder, self.work / folder, dirs_exist_ok=True)
        (self.work / "resume.tex").write_text(
            "\\documentclass{cls/resume}\n\\begin{document}\n" + body +
            "\n\\end{document}\n", encoding="utf-8",
        )

    def test_public_sample(self):
        self.check()
        self.assertTrue((self.output / "resume.pdf").is_file())
        self.assertTrue((self.output / "page-1.png").is_file())

    def test_header_variants_and_fonts(self):
        contacts = r"\name{示例同学}" + r"\contactInfo{example.org}{}{B}{}" * 5
        self.source("\n".join(
            rf"\resumeHeader[{logo}][{photo}]{{{contacts}}}\section{{教育背景}}"
            for logo in ("", "image/logo.png")
            for photo in ("", "image/identification_photo.jpeg")
        ) + r"{\fangsong 仿宋} {\ttfamily 等宽} {\songti 宋体} {\kaishu 楷书} {\heiti 黑体}")
        self.check("resume.tex")

    def test_page_target_and_stale_output(self):
        self.source(r"Page one\newpage Page two")
        self.assertIn("got 2", self.check("resume.tex", ok=False))
        self.assertTrue((self.output / "page-2.png").exists())
        self.check("resume.tex", "--pages", 2)
        self.source(r"\undefinedcommand")
        self.assertIn("XeLaTeX failed", self.check("resume.tex", ok=False))
        self.assertFalse((self.output / "resume.pdf").exists())
        self.assertFalse(list(self.output.glob("page-*.png")))

    def test_layout_errors_keep_preview(self):
        self.source(r'\mbox{\rule{26cm}{1pt}}\par\char"10FFFF')
        result = self.check("resume.tex", ok=False)
        self.assertIn(r"Overfull \hbox", result)
        self.assertIn("Missing character:", result)
        self.assertTrue((self.output / "page-1.png").exists())

    def test_job_filter_escaping_and_private_output(self):
        profile = json.loads(PROFILE.read_text(encoding="utf-8"))
        profile["sections"][0]["entries"][0]["title"] = "中国科学技术大学　软件工程"
        profile["sections"][-1]["entries"][0]["bullets"].append(
            r"R&D 20% _x #1 $5 {braces} \input{example} ~ ^"
        )
        (self.work / "profile.json").write_text(json.dumps(profile), encoding="utf-8")
        (self.work / "job.txt").write_text("Hiring for FASTAPI and SQL", encoding="utf-8")
        args = ("render_profile.py", "profile.json", "--variant", "api", "--jd", "job.txt")
        self.cli(*args)
        draft = self.work / "private" / "api" / "resume.tex"
        content = draft.read_text(encoding="utf-8")
        self.assertIn(r"中国科学技术大学\quad{}软件工程", content)
        self.assertIn("FastAPI", content)
        self.assertNotIn("文献阅读工作台", content)
        self.assertIn(r"R\&D 20\% \_x \#1 \$5 \{braces\}", content)
        self.assertNotIn(r"\input{", content)
        self.assertFalse((draft.parent / "image" / "identification_photo.jpeg").exists())
        self.check(draft)
        self.assertTrue((draft.parent / "build" / "resume.pdf").exists())
        self.assertIn("already exists", self.cli(*args, ok=False))
        self.assertIn("variant name", self.cli("render_profile.py", "profile.json", "--variant", "../outside", ok=False))

    def test_language_and_photo_options(self):
        (self.work / "job.txt").write_text("招募前端工程师", encoding="utf-8")
        self.cli("render_profile.py", PROFILE, "--variant", "web", "--jd", "job.txt",
                 "--no-logo", "--photo", TEMPLATE / "image" / "identification_photo.jpeg")
        draft = self.work / "private" / "web" / "resume.tex"
        content = draft.read_text(encoding="utf-8")
        self.assertIn("文献阅读工作台", content)
        self.assertNotIn("FastAPI", content)
        self.assertIn(r"\resumeHeader[][image/photo.jpeg]", content)
        self.check(draft)

    def test_tailor_resume_keeps_draft_when_page_check_fails(self):
        (self.work / "job.txt").write_text("Hiring a FastAPI developer", encoding="utf-8")
        result = self.cli(
            "tailor_resume.py", PROFILE, "--variant", "backend", "--jd", "job.txt",
            "--pages", 2, ok=False,
        )
        draft = self.work / "private" / "backend"
        content = (draft / "resume.tex").read_text(encoding="utf-8")
        self.assertIn("FastAPI", content)
        self.assertNotIn("文献阅读工作台", content)
        self.assertIn("Expected 2 page(s), got 1.", result)
        self.assertTrue((draft / "build" / "resume.pdf").is_file())
        self.assertTrue((draft / "build" / "page-1.png").is_file())


if __name__ == "__main__":
    unittest.main()
