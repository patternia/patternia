#!/usr/bin/env python3
"""Unit tests for scripts/check_docs.py."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_docs as cd  # noqa: E402


def block(code: str, marker: str = "") -> str:
    return f"{marker}```cpp\n{code}```\n"


class ExtractTests(unittest.TestCase):
    def test_line_marker_and_indent(self) -> None:
        text = (
            "Text\n\n"
            + block("int a;\n")
            + "\n- item\n\n"
            + '  <!-- snippet: error "no match" -->\n'
            + "  ```cpp\n  if (a) {\n    b();\n  }\n  ```\n"
        )
        first, second = cd.extract("a.md", text)
        self.assertEqual((first.line, first.code, first.kind), (4, "int a;\n", ""))
        self.assertEqual(second.code, "if (a) {\n  b();\n}\n")
        self.assertEqual((second.kind, second.detail), ("error", "no match"))
        self.assertEqual(text.splitlines()[second.line - 1], "  if (a) {")

    def test_marker_applies_to_the_next_block_only(self) -> None:
        text = block("a;\n", "<!-- snippet: c++20 -->\n") + block("b;\n")
        self.assertEqual([s.kind for s in cd.extract("a.md", text)], ["c++20", ""])

    def test_bad_markers_are_rejected(self) -> None:
        for marker in ("skip", "eror", 'error "unclosed', "cases extra"):
            with self.subTest(marker), self.assertRaises(SystemExit):
                cd.extract("a.md", block("a;\n", f"<!-- snippet: {marker} -->\n"))
        with self.assertRaises(SystemExit):
            cd.extract("a.md", "<!-- snippet: c++20 -->\ntext\n" + block("a;\n"))


class SourceTests(unittest.TestCase):
    def test_scope(self) -> None:
        self.assertTrue(cd.is_file_scope("int f(const T &t) {\n}\n"))
        self.assertTrue(cd.is_file_scope("namespace a { int b; }\n"))
        for code in (
            "for (int i : v) {\n}\n",
            "auto f = [](int v) {\n  return v;\n};\n",
            "match(v) | on(\n  is<int> >> [](int i) {\n    return i;\n  });\n",
        ):
            with self.subTest(code):
                self.assertFalse(cd.is_file_scope(code))

    def test_whole_file_gets_no_context(self) -> None:
        snippet = cd.Snippet("a.md", 1, "#include <ptn/patternia.hpp>\n")
        self.assertNotIn("context.hpp", cd.source(snippet))

    def test_cases_keep_the_line_count(self) -> None:
        code = "// note\n\n$[_ > 0]   // guard\n_ >> 1,\nint a = 0;\n"
        self.assertEqual(
            cd.wrap_cases(code).splitlines(),
            [
                "",
                "",
                "static_cast<void>($[_ > 0]);",
                "static_cast<void>(_ >> 1);",
                "int a = 0;",
            ],
        )


if __name__ == "__main__":
    unittest.main()
