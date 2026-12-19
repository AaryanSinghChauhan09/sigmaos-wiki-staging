# SigmaOS-wallpaper

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS wallpaper — Wallpaper manager — registry, per-output set/cycle/random, theme hints. SigmaOS component: **wallpaper**.

## Architecture
- **Language / Runtime:** `rust` (Tier: `standard`, Stability: `beta`)
- **Docs:** see `COMPONENT.toml` and `README.md` in the component repository.

## CLI Reference
- **Binary:** `sigmaos-wallpaper`

## Commands

```sh
usage: sigmaos-wallpaper <command> [args]
commands:
  add <id> <name> <path>
  list
  get <id>
  output <name>               register an output
  set [output] <id>           set wallpaper (no output = random)
  current <output>
  cycle <output>
  random <output>
  hint <output>               theme hint for current wallpaper
```

## Links
- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-wallpaper)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)

## Persistence

- JSON persistence with atomic writes (temp file + rename) and owner-only `0600` permissions

## See Also

- [Registry entry](Component-SigmaOS-wallpaper.md)
- [Sub-wiki home](SigmaOS-wallpaper/Home)
- [SigmaOS Home](Home)
