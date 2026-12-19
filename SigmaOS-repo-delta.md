# SigmaOS-repo-delta

Generate binary delta packages between repository package versions.

## Overview

SigmaOS-repo-delta scans a package repository directory for
`*.pkg.tar.*` archives, groups them by package name and architecture,
and emits a zstd binary delta for each consecutive version pair —
`<name>-<oldver>-<newver>-<arch>.delta.zst` — plus a `deltas` index
file (TSV: name, from-version, to-version, delta file).

Deltas use `zstd --patch-from`, which encodes only byte-level
differences between the two archives. For typical package upgrades
(most files unchanged) this is dramatically smaller than shipping the
full new package.

Inspired by Arch Linux `repo-delta` from `pacman-contrib`.

## Features

- **Version grouping**: packages grouped by name+arch, versions sorted
- **Binary deltas**: `zstd --patch-from` with `--long=27`
- **Index file**: `deltas` TSV for repo tooling
- **Roundtrip verification**: `--verify` reconstructs each delta and
  byte-compares it against the target archive
- **Keep mode**: `-k` skips already-generated deltas

## Usage

```bash
sigmaos-repo-delta /srv/repo
sigmaos-repo-delta --verify /srv/repo
sigmaos-repo-delta --keep /srv/repo
```

## Status

Implemented and verified end-to-end: delta generation, index output,
and `--verify` roundtrip reconstruction all tested against real
`.pkg.tar.zst` archives.

## See Also

- [Registry entry](Component-SigmaOS-repo-delta.md)
- [Sub-wiki home](SigmaOS-repo-delta/Home)
- [SigmaOS Home](Home)
