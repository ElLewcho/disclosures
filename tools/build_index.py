#!/usr/bin/env python3
"""Rebuild the disclosures table in README.md from the files in advisories/.

    python tools/build_index.py           rewrite the table
    python tools/build_index.py --check   fail if a file is invalid or the table is out of date

Each advisory file starts with a block of "key: value" lines between two "---" lines.
GitHub displays that block as YAML, so a value containing a colon needs double quotes.
No third-party packages are needed.
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START, END = "<!-- index:start -->", "<!-- index:end -->"

REQUIRED = ["id", "title", "vendor", "product", "status", "class", "reported", "fixed", "fixed_in", "credit"]
OPTIONAL = ["acknowledged", "cve", "advisory", "writeup"]
DATES = ["reported", "acknowledged", "fixed"]
STATUSES = {
    "fixed-prerelease": "Fixed (pre-release)",
    "fixed": "Fixed",
    "published": "Written up",
}
ID_RE = re.compile(r"^ELW-(\d{4})-(\d{3})$")


def read_front_matter(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("file must start with a '---' line")
    fields = {}
    for n, line in enumerate(lines[1:], start=2):
        if line.strip() == "---":
            return fields
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise ValueError(f"line {n}: expected 'key: value'")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] == '"':
            value = value[1:-1]
            if '"' in value or "\\" in value:
                raise ValueError(f"line {n}: no quotes or backslashes inside a quoted value")
        elif ": " in value or value.endswith(":") or " #" in value or value[:1] in set("\"'[]{}&*!|>%@`#-?,"):
            # GitHub shows this block as YAML, which is stricter than this script.
            raise ValueError(f"line {n}: put double quotes around the value of '{key.strip()}'")
        fields[key.strip()] = value
    raise ValueError("no closing '---' line")


def check(path, f):
    problems = []
    for key in REQUIRED:
        if not f.get(key):
            problems.append(f"'{key}' is missing or empty")
    for key in f:
        if key not in REQUIRED + OPTIONAL:
            problems.append(f"unknown field '{key}'")
    parsed = {}
    for key in DATES:
        if f.get(key):
            try:
                parsed[key] = date.fromisoformat(f[key])
            except ValueError:
                problems.append(f"'{key}' must be a date like 2026-12-17")
    if "reported" in parsed and "fixed" in parsed and parsed["fixed"] < parsed["reported"]:
        problems.append("'fixed' is earlier than 'reported'")
    if f.get("status") and f["status"] not in STATUSES:
        problems.append(f"'status' must be one of: {', '.join(STATUSES)}")
    if f.get("status") == "published" and not f.get("writeup"):
        problems.append("status 'published' needs a 'writeup' path")
    if f.get("writeup") and not (ROOT / f["writeup"]).is_file():
        problems.append(f"write-up file not found: {f['writeup']}")
    if f.get("credit") and not f["credit"].startswith("https://"):
        problems.append("'credit' must be an https link to the vendor's notes or advisory")
    m = ID_RE.match(f.get("id", ""))
    if not m:
        problems.append("'id' must look like ELW-2026-001")
    else:
        if not path.name.startswith(f["id"] + "-"):
            problems.append("file name must start with the id")
        if path.parent.name != m.group(1):
            problems.append(f"file belongs in advisories/{m.group(1)}/")
    return problems


def cell(text):
    return text.replace("|", "\\|")


def build_table(entries):
    if not entries:
        return "_Nothing published yet._"
    rows = [
        "| ID | Product | What | Reported | Fixed | Fixed in | Status |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for path, f in entries:
        link = path.relative_to(ROOT).as_posix()
        what = f["title"].split(": ", 1)[-1]
        what = what[:1].upper() + what[1:]
        days = (date.fromisoformat(f["fixed"]) - date.fromisoformat(f["reported"])).days
        ids = " ".join(x for x in (f.get("cve"), f.get("advisory")) if x)
        status = STATUSES[f["status"]]
        if f.get("writeup"):
            status = f"[{status}]({f['writeup']})"
        rows.append(
            f"| [{f['id']}]({link}) | {cell(f['vendor'])} {cell(f['product'])} | {cell(what)}"
            f"{' (' + cell(ids) + ')' if ids else ''} | {f['reported']} | {f['fixed']} ({days} days) |"
            f" [{cell(f['fixed_in'])}]({f['credit']}) | {status} |"
        )
    vendors = len({f["vendor"] for _, f in entries})
    noun = "disclosure" if len(entries) == 1 else "disclosures"
    vnoun = "vendor" if vendors == 1 else "vendors"
    return "\n".join(rows) + f"\n\n{len(entries)} {noun} across {vendors} {vnoun}."


def main():
    checking = "--check" in sys.argv[1:]
    entries, failed, seen = [], False, {}
    for path in sorted((ROOT / "advisories").glob("*/*.md")):
        rel = path.relative_to(ROOT).as_posix()
        try:
            f = read_front_matter(path)
            problems = check(path, f)
        except ValueError as e:
            f, problems = {}, [str(e)]
        if f.get("id") in seen:
            problems.append(f"id already used by {seen[f['id']]}")
        for p in problems:
            print(f"{rel}: {p}")
        if problems:
            failed = True
            continue
        seen[f["id"]] = rel
        entries.append((path, f))
    if failed:
        return 1
    entries.sort(key=lambda e: e[1]["id"], reverse=True)

    text = README.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1:
        print("README.md must contain the index:start and index:end markers exactly once")
        return 1
    head, rest = text.split(START)
    _, tail = rest.split(END)
    new = f"{head}{START}\n{build_table(entries)}\n{END}{tail}"
    if new == text:
        print(f"README.md is up to date ({len(entries)} entries)")
        return 0
    if checking:
        print("README.md table is out of date: run python tools/build_index.py")
        return 1
    README.write_text(new, encoding="utf-8", newline="\n")
    print(f"README.md updated ({len(entries)} entries)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
