"""Jekyll で生成したページの内容と公開対象を確認する。"""

import functools
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import unittest
from urllib.request import urlopen
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"

# 移行元のリンクを固定し、変換時に意図せず変わることを防ぐ。
# 意図してページのリンクを変更する場合は、この期待値も更新する。
EXPECTED_LINKS = [
    (
        "https://hiroshiokada.github.io/color-name/",
        "conver rgb color to name",
        "conver rgb color to name",
    ),
    (
        "https://hiroshiokada.github.io/esp-idf/",
        "This fork exists only to write and publish Japanese documentation. It is not an official Espressif tree, and it is not for firmware features, bugfixes, or releases.",
        "This fork exists only to write and publish Japanese documentation…",
    ),
    (
        "https://hiroshiokada.github.io/flowchart-drawing-tool/",
        "ブラウザ上でフローチャートやダイアグラムの作成・編集・印刷・保存ができる SPA",
        "ブラウザ上でフローチャートやダイアグラムの作成・編集・印刷・保存ができる SPA",
    ),
    (
        "https://hiroshiokada.github.io/javascript-in-14-minutes/",
        "14分 で JavaScript の基本を学ぼう (Learn the basics of JavaScript in 14 minutes の翻訳)",
        "14分で JavaScript の基本を学ぼう（翻訳版）",
    ),
    (
        "https://hiroshiokada.github.io/security-incident-news/",
        "日本と世界のセキュリティーニュース",
        "日本と世界のセキュリティーニュース",
    ),
]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.doctype = ""
        self.html_attributes = {}
        self.metas = []
        self.title_text = ""
        self.headings = []
        self.images = []
        self.links = []
        self._in_title = False
        self._in_heading = False
        self._current_link = None

    def handle_decl(self, decl):
        self.doctype = decl

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "html":
            self.html_attributes = attributes
        elif tag == "meta":
            self.metas.append(attributes)
        elif tag == "title":
            self._in_title = True
        elif tag == "h1":
            self._in_heading = True
            self.headings.append("")
        elif tag == "img":
            self.images.append(attributes)
        elif tag == "a":
            self._current_link = [attributes.get("href"), attributes.get("title"), ""]

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "h1":
            self._in_heading = False
        elif tag == "a" and self._current_link is not None:
            self.links.append(tuple(self._current_link))
            self._current_link = None

    def handle_data(self, data):
        if self._in_title:
            self.title_text += data
        if self._in_heading:
            self.headings[-1] += data
        if self._current_link is not None:
            self._current_link[2] += data


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class GeneratedSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        page_file = SITE / "index.html"
        if not page_file.is_file():
            raise RuntimeError("先に bundle exec jekyll build を実行してください。")

        cls.html = page_file.read_text(encoding="utf-8")
        cls.parser = PageParser()
        cls.parser.feed(cls.html)

        handler = functools.partial(QuietHandler, directory=str(SITE))
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.server_thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.server_thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.server_thread.join()

    def test_html_metadata_and_japanese_language(self):
        self.assertEqual(self.parser.doctype.lower(), "doctype html")
        self.assertEqual(self.parser.html_attributes.get("lang"), "ja")
        self.assertEqual(self.parser.title_text.strip(), "Hiroshi Okada")
        self.assertIn({"charset": "utf-8"}, self.parser.metas)
        self.assertTrue(
            any(
                meta.get("name") == "viewport" and "width=device-width" in meta.get("content", "")
                for meta in self.parser.metas
            )
        )

    def test_original_heading_and_icon_style_are_preserved(self):
        self.assertEqual([text.strip() for text in self.parser.headings], ["Hiroshi Okada"])
        self.assertEqual(len(self.parser.images), 1)
        self.assertEqual(self.parser.images[0].get("src"), "me.jpg")
        self.assertEqual(self.parser.images[0].get("alt"), "Hiroshi Okada icon")
        self.assertIn("vertical-align: middle", self.html)
        self.assertIn("margin-right: 0.5rem", self.html)

    def test_original_links_and_descriptions_are_preserved(self):
        self.assertEqual(self.parser.links, EXPECTED_LINKS)
        for href, _, _ in self.parser.links:
            self.assertEqual(urlsplit(href).scheme, "https")

    def test_page_and_icon_are_served_over_http(self):
        with urlopen(f"{self.base_url}/", timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertIn("text/html", response.headers.get("Content-Type", ""))
            self.assertEqual(response.read(), self.html.encode("utf-8"))

        with urlopen(f"{self.base_url}/me.jpg", timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertIn("image/jpeg", response.headers.get("Content-Type", ""))
            self.assertEqual(response.read(), (ROOT / "me.jpg").read_bytes())

    def test_maintenance_files_are_not_published(self):
        for relative_path in (
            "AGENTS.md",
            "README.md",
            "index.md",
            "Gemfile",
            "Gemfile.lock",
            "_config.yml",
            "_layouts/default.html",
            ".tasks/000-000_markdown_pages.md",
            ".github/workflows/pages.yml",
            "tests/test_site.py",
        ):
            with self.subTest(relative_path=relative_path):
                self.assertFalse((SITE / relative_path).exists())

    def test_markdown_is_the_source_not_generated_html(self):
        self.assertTrue((ROOT / "index.md").is_file())
        self.assertFalse((ROOT / "index.html").exists())
        self.assertTrue((SITE / "index.html").is_file())


if __name__ == "__main__":
    unittest.main()
