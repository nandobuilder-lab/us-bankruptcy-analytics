"""
Publish REPORT.md as an Evidence dashboard page.

REPORT.md is the source of truth; `evidence-app/pages/report.md` is generated from
it. Run this whenever REPORT.md changes so the dashboard and the written report do
not drift apart.

Evidence renders markdown through Svelte, so several constructs need handling:
  * `{` / `}`          are Svelte template delimiters
  * **untagged ``` fences are executed as SQL queries** — they must be tagged
  * relative links to sibling repo files 404 during prerender and fail the build
  * bare `<word` is parsed as an HTML/Svelte tag

This script rewrites what it can and refuses to publish what it cannot, rather
than emitting a page that fails to build or silently renders wrong.

Usage:
    python3 src/publish_report_page.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent
SOURCE = ROOT_DIR / "REPORT.md"
TARGET = ROOT_DIR / "evidence-app" / "pages" / "report.md"

FRONTMATTER = """---
title: Written Report
---

"""

INTRO = """<div class="text-sm text-gray-500 mb-6">

The full written analysis, generated from the same DuckDB database that powers the
rest of this dashboard. See also the
<a href="/presentation.html" target="_blank" rel="noopener">slide presentation</a>.

</div>

"""


def check_hazards(text: str) -> list[str]:
    problems = []
    if "{" in text or "}" in text:
        lines = [i + 1 for i, l in enumerate(text.splitlines()) if "{" in l or "}" in l]
        problems.append(f"Svelte template braces on lines {lines[:10]}")
    if "```sql" in text:
        problems.append("```sql fence would be executed as an Evidence query")
    for i, line in enumerate(text.splitlines(), 1):
        # Bare `<word` outside code fences is parsed as a tag
        if re.search(r"<[a-zA-Z/]", line) and not line.startswith("    "):
            problems.append(f"possible HTML/Svelte tag on line {i}: {line.strip()[:60]}")
            break
    return problems


def publish() -> None:
    if not SOURCE.exists():
        sys.exit(f"Source not found: {SOURCE}")

    text = SOURCE.read_text()

    problems = check_hazards(text)
    if problems:
        print("Refusing to publish — REPORT.md contains constructs Evidence cannot render:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)

    # Evidence renders the frontmatter title as the page heading, so drop the H1
    # to avoid showing it twice. Keep the subtitle line that follows it.
    lines = text.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
        while lines and not lines[0].strip():
            lines = lines[1:]

    # Evidence treats EVERY fenced code block as a query — the language tag becomes
    # the query name, so even ```text is executed and errors. Convert fences to
    # 4-space indented blocks, which render as code and are ignored by Evidence.
    out, in_fence = [], False
    for line in lines:
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out.append("")          # blank line delimits the indented block
            continue
        out.append("    " + line if in_fence else line)
    body = "\n".join(out)

    # Relative links to sibling repo files (CHAPTER11_PRIMER.md, notebooks/...) are
    # not dashboard routes; SvelteKit prerendering 404s on them and fails the build.
    # Keep the link text, drop the link.
    body, n_links = re.subn(
        r"\[([^\]]+)\]\((?!https?://|/|#)[^)]*\.(?:md|ipynb|py|csv)[^)]*\)",
        r"\1", body)
    if n_links:
        print(f"  rewrote {n_links} relative repo link(s) to plain text")

    page = FRONTMATTER + INTRO + body + "\n"

    # Check the assembled page too. `{...}` is a Svelte expression, and markdown
    # attribute syntax such as {target="_blank"} will fail the Evidence build.
    for i, line in enumerate(page.splitlines(), 1):
        if "{" in line or "}" in line:
            sys.exit(f"Refusing to publish — Svelte brace in generated page, line {i}: {line.strip()[:70]}")

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(page)

    print(f"Published {SOURCE.name} -> {TARGET.relative_to(ROOT_DIR)}")
    print(f"  {len(body.splitlines()):,} lines, {len(body):,} chars")


if __name__ == "__main__":
    publish()
