# SigmaOS-repo-delta

- Full component guide: [SigmaOS-repo-delta](../SigmaOS-repo-delta)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component repo-delta — Generate binary delta packages between repository package versions. Inspired by Arch Linux repo-delta.

## Usage
```bash
# Generate deltas for a repo
sigmaos-repo-delta /srv/repo
# Generate and verify each delta reconstructs its target
sigmaos-repo-delta --verify /srv/repo
# Skip existing deltas
sigmaos-repo-delta --keep /srv/repo
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

## See Also
- [SigmaOS Home](../Home)
