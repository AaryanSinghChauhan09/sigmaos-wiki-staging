#!/usr/bin/env python3
"""Sync staged wiki pages to per-repository GitHub Wikis.

Prerequisite: each target repo's wiki must be initialized once via the
GitHub web UI (repo → Wiki → "Create the first page") — GitHub does not
allow .wiki.git pushes before that. This script detects which wikis
exist and pushes the staged pages for those that do; repos whose wikis
are not yet initialized are skipped and reported.

Usage: python3 sync_wikis.py [--repo SigmaOS-foo] [--dry-run]
"""
import argparse
import os
import subprocess
import sys

OWNER = "AaryanSinghChauhan09"
STAGING = os.path.dirname(os.path.abspath(__file__))

def wiki_branch_state(repo):
    r = subprocess.run(
        ["git", "ls-remote", "--heads", f"https://github.com/{OWNER}/{repo}.wiki.git"],
        capture_output=True, text=True, timeout=30)
    if r.returncode != 0:
        return "unavailable"
    branches = [line.split("\t", 1)[1].removeprefix("refs/heads/")
                for line in r.stdout.splitlines() if "\trefs/heads/" in line]
    if "main" in branches:
        return "main"
    if branches:
        return "other:" + ",".join(sorted(branches))
    return "empty"

def sync_repo(repo, dry_run):
    src = os.path.join(STAGING, repo)
    if not os.path.isdir(src):
        return "no-staged-pages"
    pages = [f for f in os.listdir(src) if f.endswith(".md")]
    if not pages:
        return "no-pages"
    if dry_run:
        return f"would-push {len(pages)} pages"
    with open("/dev/null") as dn:
        pass
    # Only update Wiki repositories that already have the canonical main branch.
    import tempfile, shutil
    with tempfile.TemporaryDirectory() as td:
        clone = os.path.join(td, "wiki")
        r = subprocess.run(["git", "clone", "-q", "--branch", "main",
                            f"https://github.com/{OWNER}/{repo}.wiki.git", clone],
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            return f"clone-failed: {r.stderr.strip()[-120:]}"
        for p in pages:
            shutil.copy2(os.path.join(src, p), os.path.join(clone, p))
        subprocess.run(["git", "add", "-A"], cwd=clone, check=True)
        r = subprocess.run(["git", "-c", "user.name=SigmaOS Wiki Bot",
                            "-c", "user.email=wiki-bot@sigmaos.local",
                            "commit", "-qm", "Sync staged wiki pages"],
                           cwd=clone, capture_output=True, text=True)
        if r.returncode != 0:
            return "nothing-to-commit"
        r = subprocess.run(["git", "push", "-q"], cwd=clone,
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            return f"push-failed: {r.stderr.strip()[-120:]}"
        return f"pushed {len(pages)} pages"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", help="sync only this repo")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.repo:
        repos = [args.repo]
    else:
        repos = sorted(d for d in os.listdir(STAGING)
                       if d.startswith(("SigmaOS-", "Sigma")) and
                       os.path.isdir(os.path.join(STAGING, d)))
    synced, skipped, failed = [], [], []
    # Parallelize the Wiki branch probe — serial ls-remote calls take
    # minutes; a thread pool finishes in seconds.
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=24) as ex:
        states = dict(zip(repos, ex.map(wiki_branch_state, repos)))
    for i, repo in enumerate(repos):
        if states[repo] != "main":
            skipped.append((repo, states[repo]))
            continue
        res = sync_repo(repo, args.dry_run)
        print(f"{repo}: {res}", flush=True)
        if res.startswith(("pushed", "would-push", "nothing-to-commit")):
            synced.append(repo)
        else:
            failed.append((repo, res))
    other = [(repo, state.removeprefix("other:")) for repo, state in skipped if state.startswith("other:")]
    print(f"\nsummary: synced={len(synced)} skipped(no-main)={len(skipped)} failed={len(failed)}")
    print(f"wikis with non-main branches: {len(other)}")
    if skipped:
        print("skipped repos need Wiki initialization or migration to the main branch in GitHub")
    for repo, branches in other:
        print(f"non-main Wiki branches: {repo}: {branches}")
    for r, e in failed:
        print(f"FAILED {r}: {e}")

if __name__ == "__main__":
    main()
