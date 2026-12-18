"""Check the bundled ML examples without access to the original PDFs."""

import re
import unittest
from collections import Counter
from pathlib import Path


REFERENCES = Path(__file__).resolve().parents[1] / "references"
INDEX = (REFERENCES / "paper-segments-index.md").read_text(encoding="utf-8")
GUIDE = (REFERENCES / "ml-writing-style.md").read_text(encoding="utf-8")


def read_segment(path: Path) -> tuple[dict[str, str], str]:
    header, body = path.read_text(encoding="utf-8").split("=" * 80 + "\n\n", 1)
    return dict(line.split(": ", 1) for line in header.splitlines()), body


class PaperSegmentsTest(unittest.TestCase):
    def test_index_matches_each_paper_category_and_word_count(self) -> None:
        counts = {
            category: int(n)
            for category, n in re.findall(r"^\| `([\w-]+)/` \| .+? \| (\d+) \|$", INDEX, re.M)
        }
        files = set(REFERENCES.glob("*/*.txt"))
        self.assertEqual(Counter(path.parent.name for path in files), counts)
        self.assertEqual(len(files), 156)
        papers = set()
        for row in re.findall(r"^\| `20.+$", INDEX, re.M):
            key, venue, *cells = (cell.strip() for cell in row.strip("|").split("|"))
            paper = key.strip("`")
            self.assertNotIn(paper, papers)
            papers.add(paper)
            self.assertEqual(len(cells), len(counts))
            for category, cell in zip(counts, cells):
                if cell == "—":
                    continue
                relative = f"{category}/{paper}.txt"
                with self.subTest(segment=relative):
                    path = REFERENCES / relative
                    self.assertIn(path, files)
                    files.remove(path)
                    header, body = read_segment(path)
                    self.assertEqual(cell, f"[{len(body.split())}w]({relative})")
                    self.assertEqual(header["Source"], paper + ".pdf")
                    self.assertEqual(header["Venue"], venue)
                    self.assertEqual(header["Category"], category)
                    self.assertTrue(header["Sections"])
                    credit = f"| {paper} | [{header['Paper']}](https://"
                    self.assertEqual(INDEX.count(credit), 1)
        self.assertEqual(len(papers), 23)
        self.assertFalse(files)

    def test_guide_examples_cover_all_categories(self) -> None:
        paths = re.findall(r"\]\(([^)]+\.txt)\)", GUIDE)
        for path in paths:
            self.assertIn(f"]({path})", INDEX)
            self.assertTrue((REFERENCES / path).is_file())
        self.assertEqual(
            {Path(path).parent.name for path in paths},
            {path.parent.name for path in REFERENCES.glob("*/*.txt")},
        )

    def test_no_extraction_debris_or_publication_notes(self) -> None:
        debris = re.compile(
            r"[\x00-\x08\x0b-\x1f\x7f-\x9f\ufffd]|<latexit|sha1_base64"
            r"|^arXiv:\d|^Proceedings of the \d|\bequal contribution\b|correspondence to:",
            re.I | re.M,
        )
        for path in REFERENCES.glob("*/*.txt"):
            with self.subTest(segment=path.name):
                _, body = read_segment(path)
                self.assertIsNone(debris.search(body))

    def test_post_bibliography_sections_and_method_boundary(self) -> None:
        for category, paper, heading, stop in (
            ("related-work", "2026-watch-the-weights", "Related Works", "A Theoretical Arguments"),
            ("discussion-and-limitations", "2026-watch-the-weights", "Limitations", "Impact Statement"),
            ("discussion-and-limitations", "2025-small-singular-values", "Limitations", "Figure 7:"),
        ):
            _, body = read_segment(REFERENCES / category / f"{paper}.txt")
            self.assertEqual(body.splitlines()[0], heading)
            self.assertNotIn(stop, body)
            self.assertGreater(len(body.split()), 50)
        _, method = read_segment(REFERENCES / "method/2025-small-singular-values.txt")
        self.assertNotIn("Limitations", method.splitlines())
        self.assertIn("6 Minimal Random Matrix Theory Model", method.splitlines())


if __name__ == "__main__":
    unittest.main()
