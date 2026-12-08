#!/usr/bin/env python3
"""Generate per-component wiki pages for SigmaOS repos lacking one.

Reads each sibling ``SigmaOS-*`` checkout's ``COMPONENT.toml`` and
``README.md``/source doc headers and emits a ``SigmaOS-<name>.md`` page in
the established staging format (Overview / Features / Usage / Build & Test /
See Also). Pages are truthful: every section is derived from repository
metadata, never invented. Repos that already have a page are skipped, so the
script is safe to re-run as the fleet grows.

Usage: python3 generate_pages.py [--dry-run] [--limit N]
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import tomllib
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parent.parent
STAGING = WORKSPACE / "sigmaos-wiki-staging"
OWNER = "AaryanSinghChauhan09"

CODE_EXTS = (".rs", ".py", ".sh", ".js", ".ts", ".c", ".zig", ".nim", ".go", ".nimble")
SKIP_DIRS = {".git", "target", "node_modules", "pkgs_archive", "__pycache__", ".venv", "venv"}


def repo_description(repo: Path) -> str:
    """Best truthful one-line description for the component."""
    ct = repo / "COMPONENT.toml"
    if ct.is_file():
        try:
            data = tomllib.loads(ct.read_text(encoding="utf-8", errors="ignore"))
            desc = data.get("component", {}).get("description", "").strip()
            if desc:
                return desc
        except Exception:
            pass
    # Fall back to the crate/module doc header.
    for cand in ("src/lib.rs", "src/main.rs"):
        p = repo / cand
        if p.is_file():
            for line in p.read_text(encoding="utf-8", errors="ignore").splitlines()[:15]:
                m = re.match(r"^//!\s*(.+)", line)
                if m and not m.group(1).startswith("SigmaOS"):
                    return m.group(1).strip().rstrip(".")
    readme = repo / "README.md"
    if readme.is_file():
        for line in readme.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip().lstrip("#").strip()
            if line and not line.startswith("![") and not line.startswith("<"):
                return line.rstrip(".")
    return "SigmaOS system component."


def detect_build(repo: Path) -> list[str]:
    if (repo / "Cargo.toml").is_file():
        return ["cargo build", "cargo test"]
    if (repo / "package.json").is_file():
        return ["npm install", "npm test"]
    scripts = [p for p in repo.iterdir() if p.is_file() and p.suffix == ".sh"]
    main = repo.name.lower().removeprefix("sigmaos-")
    tool = repo / "tools-sigmaos.sh"
    if tool.is_file():
        return ["bash -n tools-sigmaos.sh", "./tools-sigmaos.sh --help"]
    if scripts:
        return [f"bash -n {scripts[0].name}"]
    if main and (repo / main).is_file():
        return [f"bash -n {main}", f"./{main} --help"]
    return []


def readme_usage(repo: Path) -> list[str]:
    """Extract the first fenced code block under a usage-ish heading."""
    readme = repo / "README.md"
    if not readme.is_file():
        return []
    text = readme.read_text(encoding="utf-8", errors="ignore")
    # Find a fenced block; prefer one near 'usage'/'example'.
    blocks = re.findall(r"```(?:bash|sh|shell)?\n(.*?)```", text, re.S)
    if not blocks:
        return []
    for b in blocks:
        if re.search(r"^\s*(sudo\s+)?(sigmaos-|\./|\w+-\w)", b, re.M):
            return [ln.rstrip() for ln in b.strip().splitlines() if ln.strip()][:8]
    return [ln.rstrip() for ln in blocks[0].strip().splitlines() if ln.strip()][:8]


def contract_links(repo: Path, all_repos: set[str]) -> list[str]:
    ct = repo / "COMPONENT.toml"
    links = []
    if ct.is_file():
        try:
            data = tomllib.loads(ct.read_text(encoding="utf-8", errors="ignore"))
            contract = data.get("contract", {})
            for key in ("depends_on", "provides"):
                for dep in contract.get(key, []) or []:
                    name = str(dep)
                    if name.startswith("SigmaOS-") and name in all_repos and name != repo.name:
                        links.append(name)
        except Exception:
            pass
    seen, out = set(), []
    for n in links:
        if n not in seen:
            seen.add(n)
            out.append(n)
    return out[:5]


def render(repo: Path, all_repos: set[str], wiki_home: bool = False) -> str:
    name = repo.name
    desc = repo_description(repo)
    lines = [
        f"# {name}",
        "",
        f"> Part of [SigmaOS](https://github.com/{OWNER}) — a modular, rolling-release operating system.",
        "",
        "## Overview",
        f"SigmaOS component {name.removeprefix('SigmaOS-')} — {desc}",
        "",
    ]
    usage = [ln for ln in readme_usage(repo) if ln not in detect_build(repo)]
    if usage:
        lines += ["## Usage", "```bash"] + usage + ["```", ""]
    build = detect_build(repo)
    if build:
        lines += ["## Build & Test", "```sh"] + build + ["```", ""]
    links = contract_links(repo, all_repos)
    see_also = [f"- [{n}](../{n}/Home)" for n in links] if wiki_home else [
        f"- [{n}](https://github.com/{OWNER}/{n})" for n in links
    ]
    if wiki_home:
        see_also.append("- [SigmaOS Home](../Home)")
    if see_also:
        lines += ["## See Also"] + see_also + [""]
    if not wiki_home:
        lines += [
            "---",
            "",
            f"Repository: [github.com/{OWNER}/{name}](https://github.com/{OWNER}/{name})",
            "",
        ]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    if not STAGING.is_dir():
        print(f"staging dir missing: {STAGING}", file=sys.stderr)
        return 2

    all_repos = {
        d.name for d in WORKSPACE.iterdir()
        if d.is_dir() and d.name.startswith("SigmaOS-") and (d / ".git").exists()
    }
    written = skipped = seen = 0
    for repo in sorted(all_repos):
        seen += 1
        page = STAGING / f"{repo}.md"
        wiki_dir = STAGING / repo
        wiki_home = wiki_dir / "Home.md"
        flat_missing = not page.exists()
        home_missing = not wiki_home.exists()
        if not flat_missing and not home_missing:
            skipped += 1
        else:
            if flat_missing:
                content = render(WORKSPACE / repo, all_repos)
                if args.dry_run:
                    print(f"would write {page.name} ({len(content)} bytes)")
                else:
                    page.write_text(content, encoding="utf-8")
            if home_missing:
                home = render(WORKSPACE / repo, all_repos, wiki_home=True)
                if args.dry_run:
                    print(f"would write {repo}/Home.md ({len(home)} bytes)")
                else:
                    wiki_dir.mkdir(exist_ok=True)
                    wiki_home.write_text(home, encoding="utf-8")
            written += 1
        if args.limit and seen >= args.limit:
            break
    print(f"{'dry-run: ' if args.dry_run else ''}wrote {written}, skipped {skipped} existing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
