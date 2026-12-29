import contextlib
import io
import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
import ask  # noqa: E402
import build  # noqa: E402


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = ask.main(list(args))
    return code, out.getvalue(), err.getvalue()


class Search(unittest.TestCase):
    def top(self, *args):
        code, out, _ = run(*args, "--json")
        self.assertEqual(code, 0)
        return json.loads(out)

    def test_finds_known_moments(self):
        for question, video in [
            ("humanoid robots by 2030", "BO31YoJyZS0"),
            ("memory injection attack success rate", "sjyuZaRUGtU"),
            ("data center the size of Denmark", "9BVpTUbjucY"),
            ("what did Vitalik say about prediction markets", "idt0jy44zoo"),
        ]:
            with self.subTest(question):
                self.assertIn(video, [r["id"].split(":")[0] for r in self.top(question, "-n", "3")])

    def test_panels_never_name_a_speaker(self):
        r = self.top("data center the size of Denmark", "-n", "1")[0]
        self.assertIsNone(r["speaker"])
        self.assertIn("Speaker not identified", r["who"])

    def test_solo_talks_do(self):
        self.assertEqual(self.top("memory injection attack success rate", "-n", "1")[0]["speaker"], "Peiyao Sheng")

    def test_filters(self):
        self.assertTrue(all(r["published"].startswith("2025") for r in self.top("agents", "--year", "2025")))
        self.assertTrue(all("Balaji" in r["who"] for r in self.top("crypto", "--speaker", "balaji")))

    def test_ids_that_start_with_a_dash(self):
        code, out, _ = run("--read=-LFmRl4JaIg:3")
        self.assertEqual(code, 0)
        self.assertIn("User Centric AI", out)

    def test_clear_failures(self):
        self.assertEqual(run("zzqx")[0], 1)
        self.assertIn("Several speakers", run("agents", "--speaker", "wang")[2])
        self.assertIn("No speaker", run("agents", "--speaker", "nobody")[2])


class Build(unittest.TestCase):
    def test_split_covers_every_word(self):
        text = " ".join(f"w{i}." for i in range(301))
        parts = build.split_block(text, 10, 110)
        self.assertEqual(" ".join(p[2] for p in parts), text)
        self.assertEqual(parts[0][:2], (10, False))
        self.assertTrue(all(p[1] for p in parts[1:]))

    def test_lineup_format(self):
        got = build.read_lineups("abc|Ann Lee (Acme); mod Bo +others")["abc"]
        self.assertEqual(got["others"], "others")
        self.assertEqual([(p["name"], p["org"], p["role"]) for p in got["people"]],
                         [("Ann Lee", "Acme", "speaker"), ("Bo", "", "moderator")])

    def test_every_link_in_the_wiki_works(self):
        broken = []
        for page in [ROOT / "README.md", ROOT / "AGENTS.md", *(ROOT / "wiki").rglob("*.md")]:
            for target in re.findall(r"(?<!\\)\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
                if not target.startswith(("http", "#")) and not (page.parent / unquote(target)).exists():
                    broken.append(f"{page.relative_to(ROOT)} -> {target}")
        self.assertEqual(broken, [])


if __name__ == "__main__":
    unittest.main()
