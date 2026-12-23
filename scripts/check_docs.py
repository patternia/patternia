#!/usr/bin/env python3
"""Compile the C++ examples in the documentation.

Every ```cpp block of README.md and docs/ (without the changelog and the
performance notes, which describe past versions) must compile against
the headers in include/. How a block is compiled depends on its text:

  - a block that includes Patternia is a whole file, compiled as is;
  - a block that defines a function is compiled at namespace scope;
  - any other block is compiled as the body of a function.

The last two see the names that tests/docs/context.hpp declares (x, p,
Point, Shape, ...) and `using namespace ptn::unqualified`. Names a block
declares itself hide those of the context.

An HTML comment on the line before a block changes what is expected:

  <!-- snippet: with FILE -->      use tests/docs/FILE as the context
  <!-- snippet: cases -->          each line is a pattern or a case
  <!-- snippet: c++20 -->          needs C++20
  <!-- snippet: error -->          must not compile
  <!-- snippet: error "TEXT" -->   must not compile, and report TEXT
  <!-- snippet: skip REASON -->    not compiled

Compiler errors point at the line in the Markdown file.

Usage:
  check_docs.py                          # g++, all files
  check_docs.py --compiler clang++ docs/api.md
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXCLUDED = ("docs/changelog/", "docs/performance/")

FENCE = re.compile(
    r"^(?P<indent>[ \t]*)```cpp[^\n]*\n(?P<code>.*?)^(?P=indent)```[ \t]*$",
    re.DOTALL | re.MULTILINE,
)
MARKER = re.compile(r"<!-- snippet: (.*?) -->\s*\Z")
INCLUDES_PATTERNIA = re.compile(
    r'^#include [<"](ptn/)?patternia\.hpp[>"]', re.MULTILINE
)
# A function definition or a namespace that starts in the first column.
FILE_SCOPE = re.compile(r"^(namespace\b|\w[\w:<>*&, ]*\([^;=\n]*\) \{$)", re.MULTILINE)
STATEMENT = re.compile(r"^(if|for|while|switch)\b")


@dataclass
class Snippet:
    path: str
    line: int  # of the first line of code
    code: str
    kind: str = ""  # of its marker, if any
    detail: str = ""

    @property
    def where(self) -> str:
        return f"{self.path}:{self.line}"


def parse_marker(text: str, where: str) -> tuple[str, str]:
    kind, _, detail = text.partition(" ")
    if kind in ("skip", "with") and detail:
        return kind, detail
    if kind == "error" and (not detail or re.fullmatch(r'"[^"]+"', detail)):
        return kind, detail.strip('"')
    if kind in ("cases", "c++20") and not detail:
        return kind, ""
    raise SystemExit(f"{where}: unknown snippet marker: {text}")


def extract(path: str, text: str) -> list[Snippet]:
    snippets = []
    markers = 0
    for match in FENCE.finditer(text):
        line = text.count("\n", 0, match.start("code")) + 1
        indent = match["indent"]
        code = "".join(
            part.removeprefix(indent) for part in match["code"].splitlines(True)
        )
        snippet = Snippet(path, line, code)
        marker = MARKER.search(text, 0, match.start())
        if marker:
            markers += 1
            snippet.kind, snippet.detail = parse_marker(marker[1], snippet.where)
        snippets.append(snippet)
    if markers != text.count("<!-- snippet:"):
        raise SystemExit(f"{path}: a snippet marker is not followed by a cpp block")
    return snippets


def is_file_scope(code: str) -> bool:
    return any(
        not STATEMENT.match(match[0]) for match in FILE_SCOPE.finditer(code)
    )


def wrap_cases(code: str) -> str:
    """Turn each line into a statement, keeping the line count."""
    lines = []
    for line in code.splitlines():
        text = line.split("//")[0].rstrip()
        if text and not text.endswith(";"):
            text = f"static_cast<void>({text.rstrip(',')});"
        lines.append(text)
    return "\n".join(lines) + "\n"


def source(snippet: Snippet) -> str:
    code = wrap_cases(snippet.code) if snippet.kind == "cases" else snippet.code
    code = f'#line {snippet.line} "{snippet.path}"\n{code}'
    if INCLUDES_PATTERNIA.search(code):
        return code
    context = snippet.detail if snippet.kind == "with" else "context.hpp"
    prelude = f'#include "{context}"\nnamespace snippet {{\n'
    prelude += "using namespace ptn::unqualified;\n"
    if is_file_scope(snippet.code):
        return f"{prelude}{code}}}\n"
    return f"{prelude}void body() {{\n{code};\n}}\n}}\n"


def check(snippet: Snippet, compiler: str, directory: str) -> str | None:
    """Compile a snippet. Returns what is wrong with it, if anything."""
    name = re.sub(r"\W", "_", snippet.where) + ".cpp"
    file = Path(directory) / name
    file.write_text(source(snippet), encoding="utf-8")
    std = "c++20" if snippet.kind == "c++20" else "c++17"
    result = subprocess.run(
        [
            compiler,
            f"-std={std}",
            "-fsyntax-only",
            f"-I{ROOT / 'include'}",
            f"-I{ROOT / 'single_include/ptn'}",
            f"-I{ROOT / 'tests/docs'}",
            str(file),
        ],
        capture_output=True,
        text=True,
        errors="replace",
    )
    output = result.stdout + result.stderr
    if snippet.kind != "error":
        return output if result.returncode else None
    if not result.returncode:
        return "compiles, but is marked as an error\n"
    if snippet.detail and snippet.detail not in output:
        return f'does not report "{snippet.detail}"\n{output}'
    return None


def default_files() -> list[str]:
    docs = sorted(
        path.relative_to(ROOT).as_posix() for path in (ROOT / "docs").rglob("*.md")
    )
    return ["README.md"] + [d for d in docs if not d.startswith(EXCLUDED)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--compiler", default=os.environ.get("CXX", "g++"))
    parser.add_argument("--jobs", type=int, default=os.cpu_count())
    parser.add_argument("files", nargs="*", help="Markdown files, from the root")
    args = parser.parse_args()

    snippets: list[Snippet] = []
    for name in args.files or default_files():
        snippets += extract(name, (ROOT / name).read_text(encoding="utf-8"))
    compiled = [s for s in snippets if s.kind != "skip"]

    failed = 0
    with tempfile.TemporaryDirectory() as directory:
        with ThreadPoolExecutor(args.jobs) as pool:
            problems = pool.map(
                lambda s: check(s, args.compiler, directory), compiled
            )
            for snippet, problem in zip(compiled, problems):
                if problem:
                    failed += 1
                    print(f"FAIL {snippet.where}\n{problem}")
    print(
        f"{len(compiled) - failed} of {len(compiled)} examples are correct, "
        f"{len(snippets) - len(compiled)} skipped"
    )
    return 1 if failed or not compiled else 0


if __name__ == "__main__":
    sys.exit(main())
