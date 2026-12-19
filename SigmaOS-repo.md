# SigmaOS-repo

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component repo — SigmaOS binary overlay repository — pacman repo-add layout, GPG signing, and publish tooling for repo.sigmaos

## Usage
```bash
repo.sigmaos/
  stable/x86_64/     # snapshot-tested overlay (repo.db, *.pkg.tar.*)
  unstable/x86_64/   # rolling overlay
keys/                # public keys only — private signing key stays offline
docs/                # key lifecycle, signing and release procedures
scripts/
  repo-update.sh     # repo-add + GPG sign a branch
  repo-publish.sh    # rsync a branch to the mirror
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-repo](https://github.com/AaryanSinghChauhan09/SigmaOS-repo)

## See Also

- [Registry entry](Component-SigmaOS-repo.md)
- [Sub-wiki home](SigmaOS-repo/Home)
- [SigmaOS Home](Home)
