"""Offline checks for this repository's documented Markdown authoring subset."""

from __future__ import annotations

import html
import json
import os
from pathlib import Path
import re
import sys
import unittest
from urllib.parse import unquote, urlsplit


MODULES = (
    "Purview DLP",
    "Purview IRM",
    "Purview MIP",
    "Purview DSPM",
    "Agent 365 and Secure AI",
    "Purview DSI",
    "Purview DLM",
    "Purview Records Management",
    "Purview eDiscovery",
    "Purview Communication Compliance",
    "Purview Audit",
    "Compliance Management",
    "End to End Use Cases",
)
AREAS = (*MODULES, "Lab Foundations")
SKIP = {".git", "__pycache__", "Sources"}
LANDING_HEADINGS = [
    "By the end you will have\u2026",
    "The big picture",
    "Lab steps",
    "Prerequisites",
    "How to use this guide",
    "Key references",
]
LANDING_BUDGET = 700
STEP_BUDGET = 600
BUDGET_FILE = "tools/word_budget_baseline.json"
STEP_NAME = re.compile(r"Step([1-9]\d*)-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*\.md")
RESERVED = re.compile(r"^(CON|PRN|AUX|NUL|COM[1-9\u00b9\u00b2\u00b3]|LPT[1-9\u00b9\u00b2\u00b3])(?:\.|$)", re.I)


def windows_name_error(name: str) -> bool:
    return bool(
        name.endswith((" ", "."))
        or re.search(r'[<>:"/\\|?*\x00-\x1f]', name)
        or RESERVED.match(name)
    )


def word_count(text: str) -> int:
    """Whitespace-separated tokens. `wc -w` can report slightly fewer for symbol-only tokens."""
    return len(text.split())


def mask(text: str) -> str:
    return re.sub(r"[^\n]", " ", text)


def prose(text: str, errors: list[str] | None = None) -> str:
    """Mask fenced examples/comments, preserving offsets for diagnostics."""
    output = []
    fence = None
    for number, line in enumerate(text.splitlines(keepends=True), 1):
        match = re.match(r" {0,3}(`{3,}|~{3,})(.*)$", line.rstrip("\r\n"))
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
            output.append(mask(line))
        elif match:
            fence = match[1]
            if not match[2].strip() and errors is not None:
                errors.append(f"line {number}: code fence needs a language")
            output.append(mask(line))
        else:
            output.append(line)
    if fence and errors is not None:
        errors.append("unclosed code fence")
    return re.sub(r"<!--.*?-->", lambda m: mask(m[0]), "".join(output), flags=re.S)


def slug(heading: str) -> str:
    heading = re.sub(r"!?\[([^\]]+)\]\([^)]*\)", r"\1", heading)
    heading = html.unescape(re.sub(r"<[^>]*>", "", heading))
    return "".join(c for c in heading.lower() if c.isalnum() or c in "_- ").replace(" ", "-")


def headings(text: str) -> list[tuple[int, str, str]]:
    used: set[str] = set()
    result = []
    for match in re.finditer(r"^(#{1,6})[ \t]+(.+?)[ \t]*$", prose(text), re.M):
        title = re.sub(r"[ \t]+#+$", "", match[2])
        base = slug(title)
        anchor = base
        suffix = 0
        while anchor in used:
            suffix += 1
            anchor = f"{base}-{suffix}"
        used.add(anchor)
        result.append((len(match[1]), title, anchor))
    return result


def destination(value: str) -> str:
    value = value.strip()
    if value.startswith("<"):
        end = value.find(">")
        return value[1:end] if end >= 0 else value
    # Optional Markdown link titles are not part of the target.
    return re.sub(r"""\s+(?:"[^"]*"|'[^']*'|\([^()]*\))\s*$""", "", value)


def links(text: str, errors: list[str] | None = None) -> list[str]:
    clean = prose(text)
    clean = re.sub(r"(`+).*?\1", lambda m: mask(m[0]), clean, flags=re.S)
    if re.search(r"<(?:a|img)\b", clean, re.I) and errors is not None:
        errors.append("raw HTML links/images are unsupported; use Markdown")
    result = []
    definitions: dict[str, str] = {}

    def definition(match: re.Match) -> str:
        key = " ".join(match[1].lower().split())
        target = destination(match[2])
        if key in definitions and errors is not None:
            errors.append(f"duplicate reference definition: {key}")
        definitions[key] = target
        result.append(target)
        return mask(match[0])

    clean = re.sub(r"^ {0,3}\[([^\]]+)\]:[ \t]*(.+)$", definition, clean, flags=re.M)
    spans = []
    for match in re.finditer(r"!?\[[^\]\n]*\]\(", clean):
        start = match.end()
        depth = 1
        end = start
        while end < len(clean) and depth:
            if clean[end] == "\\":
                end += 2
                continue
            if clean[end] == "(":
                depth += 1
            elif clean[end] == ")":
                depth -= 1
            end += 1
        if depth:
            if errors is not None:
                errors.append("unclosed inline Markdown link")
            continue
        result.append(destination(clean[start:end - 1]))
        spans.append((match.start(), end))
    for start, end in reversed(spans):
        clean = clean[:start] + mask(clean[start:end]) + clean[end:]

    def reference(match: re.Match) -> str:
        key = " ".join((match[2] or match[1]).lower().split())
        if key not in definitions and errors is not None:
            errors.append(f"undefined reference: {key}")
        return mask(match[0])

    clean = re.sub(r"!?\[([^\]\n]+)\]\[([^\]\n]*)\]", reference, clean)
    # Known shortcut references resolve through definitions, already checked.
    return result


def section(text: str, title: str) -> str:
    match = re.search(rf"^## {re.escape(title)}\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match[1] if match else ""


def marked(text: str, name: str) -> str:
    match = re.search(rf"<!-- {name}:start -->(.*?)<!-- {name}:end -->", text, re.S)
    return match[1] if match else ""


def table_rows(text: str) -> list[list[str]]:
    return [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in text.splitlines()
        if line.strip().startswith("|") and not re.fullmatch(r"[\s|:\-]+", line)
    ]


def tree_paths(text: str) -> set[str]:
    paths = set()
    parents: list[str] = []
    for line in text.splitlines():
        match = re.match(r"^((?:[| ]   )*)[|`]-- (.+)$", line)
        if not match:
            continue
        depth = len(match[1]) // 4
        name = match[2].rstrip("/")
        parents = parents[:depth]
        path = "/".join([*parents, name])
        paths.add(path)
        if match[2].endswith("/"):
            parents.append(name)
    return paths


def separators_valid(text: str, skip_first: bool = False) -> bool:
    previous = ""
    for line in prose(text).splitlines():
        if line.startswith("## "):
            if not skip_first and previous != "---":
                return False
            skip_first = False
        if line.strip():
            previous = line.strip()
    return True


class Validator:
    def __init__(self, root: Path):
        self.root = root.resolve()
        self.errors: list[str] = []
        self.files: set[str] = set()
        self.dirs: set[str] = set()
        self.docs: dict[str, str] = {}
        self.allowances: dict[str, int] | None = None

    def error(self, path: str, message: str) -> None:
        self.errors.append(f"{path}: {message}")

    def require(self, condition: bool, path: str, message: str) -> None:
        if not condition:
            self.error(path, message)

    def inventory(self) -> None:
        for parent, dirs, files in os.walk(self.root, followlinks=False):
            names: set[str] = set()
            for name in [*dirs, *files]:
                if name in SKIP or name.endswith((".pyc", ".pyo")):
                    continue
                path = Path(parent) / name
                relative = path.relative_to(self.root).as_posix()
                self.require(not windows_name_error(name), relative, "Windows-unsafe name")
                self.require(name.casefold() not in names, relative, "case-insensitive name collision")
                names.add(name.casefold())
                if path.is_symlink():
                    self.error(relative, "symlinks are not allowed")
                    continue
                if path.is_dir():
                    self.dirs.add(relative)
                else:
                    self.files.add(relative)
                    if path.suffix.lower() == ".md":
                        try:
                            self.docs[relative] = path.read_text(encoding="utf-8")
                        except UnicodeError:
                            self.error(relative, "Markdown must be UTF-8")
            dirs[:] = [d for d in dirs if d not in SKIP and not (Path(parent) / d).is_symlink()]

    def link(self, source: str, target: str) -> None:
        try:
            parsed = urlsplit(target)
        except ValueError:
            self.error(source, f"invalid URL: {target}")
            return
        if parsed.scheme in {"https", "http", "mailto"}:
            return
        if parsed.scheme or parsed.netloc or target.startswith("/"):
            self.error(source, f"link must be repository-relative or public HTTP(S): {target}")
            return
        if not target:
            self.error(source, "empty link target")
            return
        if re.search(r"[ ()\\]", target) or re.search(r"%(?![0-9a-fA-F]{2})", target):
            self.error(source, f"encode spaces/parentheses and use URL separators: {target}")
        path = unquote(parsed.path)
        if "\\" in path or any(p.lower() == "sources" for p in path.split("/")):
            self.error(source, f"forbidden Sources or backslash link: {target}")
            return
        if re.search(r"[\x00-\x1f:]", path):
            self.error(source, f"invalid local path: {target}")
            return
        candidate = (self.root / source).parent / path if path else self.root / source
        lexical = Path(os.path.abspath(candidate))
        resolved = candidate.resolve()
        if not resolved.is_relative_to(self.root):
            self.error(source, f"link escapes repository: {target}")
            return
        relative = lexical.relative_to(self.root).as_posix()
        if relative in self.dirs or relative == ".":
            relative = f"{relative}/README.md" if relative != "." else "README.md"
        if relative not in self.files:
            self.error(source, f"missing target or wrong case: {target}")
        elif parsed.fragment:
            anchors = {anchor for _, _, anchor in headings(self.docs.get(relative, ""))}
            self.require(unquote(parsed.fragment) in anchors, source, f"missing anchor: {target}")

    def markdown(self) -> None:
        for path, text in self.docs.items():
            problems: list[str] = []
            prose(text, problems)
            for target in links(text, problems):
                self.link(path, target)
            for problem in problems:
                self.error(path, problem)
            for line in prose(text).splitlines():
                for icon, label in (("\U0001f4a1", "Why"), ("\u26a0\ufe0f", "Watch out"), ("\U0001f50d", "Prove it to yourself")):
                    if line.startswith(icon):
                        self.require(line.startswith(f"{icon} **{label}**"), path, f"callout must use {label}")

    def lab(self, directory: str) -> None:
        landing_path = f"{directory}/README.md"
        text = self.docs.get(landing_path, "")
        self.require(bool(text), landing_path, "lab landing page required")
        if not text:
            return
        title = text.splitlines()[0]
        name = directory.split("/")[-1]
        self.require(bool(re.fullmatch(rf"# .+ \u2014 {re.escape(name)}", title)), landing_path, "title must be Product \u2014 Lab Name")
        lines = text.splitlines()
        self.require(len(lines) > 2 and lines[2].startswith("> **Goal of this lab:** "), landing_path, "goal must follow the title")
        self.require([h for level, h, _ in headings(text) if level == 2] == LANDING_HEADINGS, landing_path, "landing section order")
        self.require(separators_valid(text, skip_first=True), landing_path, "separator required before landing sections after the first")
        records = dict(row for row in table_rows(text.split("## ", 1)[0]) if len(row) == 2)
        for field in ("Level", "Lifecycle", "Last tested", "Consenting stewards", "Tested environment", "Tested prerequisites", "Evidence", "Limitations", "Cleanup results"):
            self.require(bool(records.get(field)), landing_path, f"missing record: {field}")
        self.require(records.get("Level") in {"Beginner", "Intermediate", "Advanced"}, landing_path, "invalid level")
        self.require(records.get("Lifecycle") in {"draft", "validated", "needs-review", "retired"}, landing_path, "invalid lifecycle")
        self.require("**Provenance:**" in text, landing_path, "missing provenance record")
        diagram = re.search(r"```text\n(.*?)\n```", section(text, "The big picture"), re.S)
        self.require(bool(diagram) and diagram[1].isascii(), landing_path, "big picture needs ASCII text fence")
        self.require("```mermaid" not in section(text, "The big picture"), landing_path, "landing big picture must not use Mermaid")
        step_paths = sorted(
            (p for p in self.files if str(Path(p).parent).replace("\\", "/") == directory and Path(p).name.startswith("Step")),
            key=lambda p: int(STEP_NAME.fullmatch(Path(p).name)[1]) if STEP_NAME.fullmatch(Path(p).name) else 0,
        )
        numbers = []
        for path in step_paths:
            match = STEP_NAME.fullmatch(Path(path).name)
            self.require(bool(match), path, "invalid sequential step filename")
            if match:
                numbers.append(int(match[1]))
        self.require(bool(numbers) and numbers == list(range(1, len(step_paths) + 1)), landing_path, "steps must be sequential from 1")
        rows = table_rows(section(text, "Lab steps"))
        self.require(bool(rows) and rows[0] == ["#", "File", "What you do", "Hands-on?", "Duration"], landing_path, "lab steps table header")
        rows = rows[1:]
        self.require(len(rows) == len(step_paths), landing_path, "table must list every step exactly once")
        total = 0
        for index, path in enumerate(step_paths):
            step_text = self.docs.get(path, "")
            number = index + 1
            duration = re.search(r"\*\*Duration:\*\* ([1-9]\d*) minutes \| \*\*Mode:\*\* (Hands-on|Concepts)", step_text)
            self.require(bool(duration), path, "duration and mode required")
            if duration:
                minutes, mode = int(duration[1]), duration[2]
                total += minutes
                if index < len(rows):
                    expected_mode = "Yes: Hands-on" if mode == "Hands-on" else "No: Concepts"
                    self.require(len(rows[index]) == 5 and rows[index][0] == str(number) and
                                 links(rows[index][1]) == [Path(path).name] and
                                 rows[index][3:] == [expected_mode, f"{minutes} minutes"],
                                 landing_path, f"step {number} table entry disagrees with file")
            self.step(path, step_text, number, step_paths, duration[2] if duration else "")
        active = re.search(r"\*\*Total active time:\*\* (\d+) minutes", text)
        self.require(bool(active) and int(active[1]) == total, landing_path, "active total must equal step durations")
        self.require("**Preparation time:**" in text and "**Propagation/processing waits:**" in text, landing_path, "separate preparation and waits")
        prerequisites = table_rows(section(text, "Prerequisites"))
        self.require(bool(prerequisites) and prerequisites[0] == ["You need\u2026", "Why"], landing_path, "prerequisite table header")
        if step_paths:
            first_title = self.docs.get(step_paths[0], "").splitlines()
            expected = f"> **Ready?** Start with [{first_title[0][2:]}]({Path(step_paths[0]).name}) \u2192" if first_title else ""
            self.require([line for line in text.splitlines() if line.strip()][-2:] == ["---", expected], landing_path, "ready footer must point to Step 1")

    def step(self, path: str, text: str, number: int, paths: list[str], mode: str) -> None:
        self.require(bool(re.match(rf"# Step {number} \u2014 .+\n", text)), path, "step title/number")
        intro = text.split("## Table of Contents", 1)[0]
        self.require("> **Goal:** " in intro, path, "step goal required before ToC")
        h2 = [(title, anchor) for level, title, anchor in headings(text) if level == 2]
        self.require(bool(h2) and h2[0][0] == "Table of Contents", path, "Table of Contents must be first section")
        self.require(bool(h2) and h2[-1][0] == "References", path, "References must be last section")
        expected_checklist = "\u2705 What you took away" if number == len(paths) else (
            "\u2705 What you built" if mode == "Hands-on" else "\u2705 What you learned")
        self.require(len(h2) >= 4 and h2[-2][0] == expected_checklist, path, "completion checklist missing or wrong mode")
        checklist = section(text, expected_checklist)
        self.require("- [ ] " in checklist and not re.search(r"- \[[xX]\]", checklist), path, "completion checklist needs unchecked entries")
        content = h2[1:-2]
        self.require(bool(content) and all(title.startswith(f"{number}.{i} ") for i, (title, _) in enumerate(content, 1)), path, "content sections must be numbered sequentially")
        toc = links(section(text, "Table of Contents"))
        self.require(toc == [f"#{anchor}" for _, anchor in h2[1:]], path, "ToC must link every other level-two section in order")
        self.require(separators_valid(text), path, "separator required before each level-two heading")
        if number < len(paths):
            next_text = self.docs.get(paths[number], "")
            next_title = next_text.splitlines()[0][2:] if next_text else ""
            expected = f"\u27a1\ufe0f **Continue:** [{next_title}]({Path(paths[number]).name})"
        else:
            name = path.split("/")[-2]
            expected = f"\u27a1\ufe0f **Continue:** Return to the [{name}](README.md) landing page."
        self.require(text.rstrip().endswith(expected), path, "incorrect Continue footer")
        if number > 1:
            self.require(Path(paths[number - 2]).name in links(text), path, "link back to prerequisite step required")

    def catalogue(self) -> None:
        root = self.docs.get("README.md", "")
        start = self.docs.get("START-HERE.md", "")
        for path in ("README.md", "START-HERE.md", "CONTRIBUTING.md", "GOVERNANCE.md"):
            self.require(path in self.docs, path, "required root document missing")
        tree = tree_paths(marked(root, "tree"))
        self.require(tree == self.files | self.dirs, "README.md", f"tree differs from files/directories: {sorted(tree ^ (self.files | self.dirs))}")
        catalogue_rows = table_rows(marked(root, "catalogue"))[1:]
        catalogue_links = [target for row in catalogue_rows for target in links(" | ".join(row))]
        self.require(catalogue_links == [f"{area.replace(' ', '%20')}/README.md" for area in MODULES], "README.md", f"catalogue must list the {len(MODULES)} exact modules in agreed order")
        for area, row in zip(MODULES, catalogue_rows):
            expected = f"[{area}]({area.replace(' ', '%20')}/README.md)"
            self.require(len(row) == 3 and row[0] == expected, "README.md", f"catalogue label/columns must match {area}")
        labs = []
        for area in AREAS:
            index = f"{area}/README.md"
            text = self.docs.get(index, "")
            self.require(bool(text) and text.startswith(f"# {area}\n"), index, "area index/title required")
            self.require(f"{area.replace(' ', '%20')}/README.md" in links(start), "START-HERE.md", f"missing area: {area}")
            local_labs = sorted(d for d in self.dirs if d.startswith(area + "/") and d.count("/") == 1)
            expected_links = [f"{d.split('/')[-1].replace(' ', '%20').replace('(', '%28').replace(')', '%29')}/README.md" for d in local_labs]
            module_links = links(section(text, "Labs"))
            self.require(sorted(module_links) == sorted(expected_links), index, "lab table must match actual lab directories")
            self.require(bool(section(text, "Suggested order")), index, "suggested order section required")
            if local_labs:
                self.require("No real labs" not in text and "None yet" not in text, index, "remove stale no-labs statement")
                for target in expected_links:
                    self.require(target in links(section(text, "Suggested order")), index, "suggested order must link each lab")
                if area in MODULES:
                    row = catalogue_rows[MODULES.index(area)] if len(catalogue_rows) > MODULES.index(area) else []
                    self.require(len(row) == 3 and row[2] != "None", "README.md", f"update availability for {area}")
            elif area in MODULES:
                row = catalogue_rows[MODULES.index(area)] if len(catalogue_rows) > MODULES.index(area) else []
                self.require(len(row) == 3 and row[1:] == ["Planned", "None"], "README.md", f"empty module must remain Planned / None: {area}")
            for directory in local_labs:
                self.lab(directory)
                labs.append(f"{directory}/README.md")
        listed = [unquote(target) for target in links(marked(root, "labs"))]
        self.require(sorted(listed) == sorted(labs), "README.md", "lab ToC must match actual labs")
        if labs:
            self.require("no real labs" not in root.lower() and "no real labs" not in start.lower(), "README.md / START-HERE.md", "update scaffold-only availability statements")
        for lab in labs:
            encoded = lab.replace(" ", "%20").replace("(", "%28").replace(")", "%29")
            phase_rows = "\n".join(line for line in start.splitlines() if line.startswith("|"))
            self.require(encoded in links(phase_rows), "START-HERE.md", f"phase row missing lab: {lab}")
            click = re.search(rf'^\s*click ([A-Za-z]\w*) "{re.escape(encoded)}"\s*$', start, re.M)
            self.require(bool(click), "START-HERE.md", f"map needs click node with encoded lab path: {lab}")
            if click:
                node = click[1]
                self.require(bool(re.search(rf"^\s*{node}\[", start, re.M)), "START-HERE.md", f"missing node definition: {node}")
                edges = re.findall(r"^\s*(\w+)\s+(?:-->|-\.->)\s+(\w+)\s*$", start, re.M)
                incoming = [source for source, target in edges if target == node]
                self.require(bool(incoming), "START-HERE.md", f"map needs incoming dependency or entry edge: {node}")
                if incoming == ["entry"]:
                    self.require(bool(re.search(rf"^\s*class {node} standalone\s*$", start, re.M)), "START-HERE.md", f"entry lab needs standalone class: {node}")
        for target in re.findall(r'^\s*click \w+ "([^"]+)"', start, re.M):
            self.link("START-HERE.md", target)

    def load_allowances(self) -> None:
        """Budgets are enforced only where the baseline file exists."""
        path = self.root / BUDGET_FILE
        if not path.is_file():
            return
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, UnicodeError):
            self.error(BUDGET_FILE, "word budget baseline must be valid UTF-8 JSON")
            return
        valid = isinstance(data, dict) and all(
            isinstance(key, str) and isinstance(value, int) and not isinstance(value, bool) and value > 0
            for key, value in data.items())
        self.require(valid, BUDGET_FILE, "word budget baseline must map lab page paths to positive word counts")
        if valid:
            self.allowances = data

    def lab_pages(self) -> dict[str, int]:
        """Lab landing and step pages in module areas, with the budget for each."""
        pages = {}
        for path in sorted(self.docs):
            parts = path.split("/")
            if len(parts) != 3 or parts[0] not in AREAS:
                continue
            if parts[2] == "README.md":
                pages[path] = LANDING_BUDGET
            elif STEP_NAME.fullmatch(parts[2]):
                pages[path] = STEP_BUDGET
        return pages

    def budgets(self) -> None:
        """A page may not exceed its budget, or its recorded allowance if that is higher."""
        if self.allowances is None:
            return
        pages = self.lab_pages()
        for path, budget in pages.items():
            words = word_count(self.docs[path])
            limit = max(budget, self.allowances.get(path, 0))
            self.require(words <= limit, path,
                         f"{words} words exceeds the {limit}-word limit (budget {budget}); cut before adding")
        for path in self.allowances:
            self.require(path in pages, BUDGET_FILE, f"allowance for a page that is not a lab page: {path}")

    def tightened_allowances(self) -> dict[str, int]:
        """Lower each allowance to the current count; never raise one or add one."""
        pages = self.lab_pages()
        result = {}
        for path, allowance in (self.allowances or {}).items():
            if path not in pages:
                continue
            words = min(allowance, word_count(self.docs[path]))
            if words > pages[path]:
                result[path] = words
        return dict(sorted(result.items()))

    def run(self) -> list[str]:
        self.inventory()
        self.load_allowances()
        self.markdown()
        self.catalogue()
        self.lab("templates/Lab Authoring")
        self.budgets()
        return self.errors


def tighten(root: Path) -> int:
    validator = Validator(root)
    validator.inventory()
    validator.load_allowances()
    if validator.allowances is None:
        print(f"No usable {BUDGET_FILE}; nothing to tighten.", file=sys.stderr)
        return 1
    tightened = validator.tightened_allowances()
    lowered = sum(1 for path, words in tightened.items() if words < validator.allowances[path])
    removed = len(validator.allowances) - len(tightened)
    (root / BUDGET_FILE).write_text(json.dumps(tightened, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Word budget baseline tightened: {lowered} lowered, {removed} removed, {len(tightened)} remaining.")
    return 0


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    if sys.argv[1:] == ["--tighten-budgets"]:
        return tighten(root)
    suite = unittest.defaultTestLoader.discover(str(root / "tools"), pattern="test_validate_content.py")
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    validator = Validator(root)
    errors = validator.run()
    for error in errors:
        print(error, file=sys.stderr)
    if not result.wasSuccessful() or errors:
        print(f"Content checks failed: {len(errors)} repository error(s).", file=sys.stderr)
        return 1
    print(f"Content checks passed: {len(validator.files)} files, {len(validator.docs)} Markdown documents; regression tests passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
