# SigmaOS-pkgs

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component pkgs — Omarchy package set model (omacom/sigmaos-pkgs port)

## Usage
```bash
It publishes `master`'s version of each named package, reusing a build
artifact when one exists and building otherwise. With no artifact, it skips a
package that `edge` already holds at that version for that architecture; bump
`pkgrel` to publish that one again. Spell the names as the directories under
`pkgbuilds/`: an unknown name is ignored and the run still passes.
A fast-ring package `edge` already holds is not skipped everywhere: every
publish run ends by bringing `rc` and `stable` in line with `edge` for its
fast-ring packages (`bin/promote-channel --fast-ring`), copying `edge`'s file
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-pkgs](https://github.com/AaryanSinghChauhan09/SigmaOS-pkgs)

## See Also

- [Registry entry](Component-SigmaOS-pkgs.md)
- [Sub-wiki home](SigmaOS-pkgs/Home)
- [SigmaOS Home](Home)
