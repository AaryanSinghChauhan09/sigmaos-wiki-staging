# SigmaOS-package-builder

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component package-builder — Package building and bundling

## Usage
```bash
sigmaos-package-builder add-recipe <id> <name> <version> <format> <source> <script> <output> <env>
sigmaos-package-builder remove-recipe <id>
sigmaos-package-builder list-recipes
sigmaos-package-builder add-env <id> <name> <base> <path>
sigmaos-package-builder remove-env <id>
sigmaos-package-builder list-envs
sigmaos-package-builder record-build <recipe> [success] [output]
sigmaos-package-builder history
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-package-builder)
- [Full component guide](../SigmaOS-package-builder)

