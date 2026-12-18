"""Tests de render() en update_posts.py. Sin internet ni dependencias:

    python3 -m unittest discover -s scripts
"""
import unittest

from update_posts import END, START, render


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


if __name__ == "__main__":
    unittest.main()
