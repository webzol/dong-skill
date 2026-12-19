"""公众号打包回归测试。无需网络或浏览器。"""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "wrap_preview.py"
IMAGE = '<img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///ywAAAAAAQABAAACAUwAOw==">'
BODY = '<section><p><span leaf="">正文</span></p>' + IMAGE + '</section>'


class ArticlePreview(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def pack(self, body, alternate=None, article=True, fail=False):
        source = self.root / "source.html"
        source.write_text(body, encoding="utf-8")
        args = [sys.executable, "-X", "utf8", str(SCRIPT), "source.html", "preview.html"]
        if article:
            args.append("--article")
        if alternate is not None:
            (self.root / "alt.html").write_text(alternate, encoding="utf-8")
            args.extend(["--default-label", "快讯", "--variant", "新智元", "alt.html"])
        result = subprocess.run(args, cwd=self.root, capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, int(fail), result.stderr)
        self.assertEqual(source.read_text(encoding="utf-8"), body)
        output = self.root / "preview.html"
        if fail:
            self.assertFalse(output.exists())
            self.assertIn("生成预览失败", result.stderr)
            return
        return output.read_text(encoding="utf-8")

    def test_both_versions_share_images_but_have_separate_dividers(self):
        page = self.pack(BODY, BODY.replace("正文", "备选稿"))
        self.assertIn("备选稿", page)
        self.assertEqual(page.count("data:image/"), 1)
        self.assertEqual(page.count("<hr "), 2)
        self.assertNotIn("{{", page)

    def test_plain_typesetting_unchanged(self):
        self.assertNotIn("<hr ", self.pack(BODY, article=False))

    def test_repack_keeps_only_one_divider(self):
        page = self.pack(BODY)
        self.assertEqual(page.count("<hr "), 1)
        start = page.index("<hr ")
        divider = page[start:page.index(">", start) + 1]
        self.assertEqual(self.pack(BODY + divider).count("<hr "), 1)

    def test_invalid_sources(self):
        for bad in ("", "{{IMG_A}}", "<h1>重复</h1>", BODY + "<hr>",
                    '<img src="https://example.org/image.png">'):
            with self.subTest(bad=bad):
                self.pack(bad, fail=True)
                self.pack(BODY, bad, fail=True)
        self.pack(BODY, BODY + IMAGE, fail=True)


if __name__ == "__main__":
    unittest.main()
