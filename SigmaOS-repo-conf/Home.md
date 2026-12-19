# SigmaOS-repo-conf

- Full component guide: [SigmaOS-repo-conf](../SigmaOS-repo-conf)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component repo-conf — Repository management for SigmaOS package sources

## Usage
```bash
# Add a repository
sigmaos-repo-conf add core core https://mirror.sigmaos.org/$repo/os/$sigmaos
# List repositories
sigmaos-repo-conf list
# Render pacman.conf snippet
sigmaos-repo-conf render
# Remove a repository
sigmaos-repo-conf remove core
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
