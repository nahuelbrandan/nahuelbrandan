"""Tests de render() en update_posts.py. Sin internet ni dependencias:

    python3 -m unittest discover -s scripts
"""
import unittest

from update_posts import COUNT, END, START, parse, render


class RenderTest(unittest.TestCase):
    def test_escapa_titulo_y_link(self):
        out = render([("2026-12-18", 'Listas <ul> & "Q&A"', 'https://x.com/a?b=1&c="2"')])
        self.assertIn(
            '<li>2026-12-18 &nbsp;<a href="https://x.com/a?b=1&amp;c=&quot;2&quot;">'
            "Listas &lt;ul&gt; &amp; &quot;Q&amp;A&quot;</a></li>",
            out,
        )
        self.assertNotIn("<ul> &", out)

    def test_titulo_comun_no_cambia(self):
        out = render([("2026-10-27", "Ni siquiera yo", "https://nahuelbrandan.com/blog/ni-siquiera-yo/")])
        self.assertEqual(
            out,
            f"{START}\n<ul>\n"
            '<li>2026-10-27 &nbsp;<a href="https://nahuelbrandan.com/blog/ni-siquiera-yo/">Ni siquiera yo</a></li>'
            f"\n</ul>\n{END}",
        )


def _feed(*entradas):
    cuerpo = "".join(
        f"<entry><title>{t}</title><published>2026-12-1{i}T00:00:00Z</published>"
        + (f'<link rel="alternate" href="{u}"/>' if u else "")
        + "</entry>"
        for i, (t, u) in enumerate(entradas)
    )
    return f'<feed xmlns="http://www.w3.org/2005/Atom">{cuerpo}</feed>'.encode()


class ParseTest(unittest.TestCase):
    def test_saltea_entradas_sin_link(self):
        posts = parse(_feed(("Sin link", ""), ("A", "https://x.com/a"), ("B", "https://x.com/b")))
        self.assertEqual([t for _, t, _ in posts], ["A", "B"])

    def test_trae_como_mucho_count(self):
        posts = parse(_feed(*[(f"P{i}", f"https://x.com/{i}") for i in range(COUNT + 2)]))
        self.assertEqual(len(posts), COUNT)
        self.assertEqual(posts[0], ("2026-12-10", "P0", "https://x.com/0"))


if __name__ == "__main__":
    unittest.main()
