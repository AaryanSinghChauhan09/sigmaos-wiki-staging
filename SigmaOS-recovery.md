# SigmaOS-recovery

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Provides a minimal recovery mode for a broken SigmaOS install: - recovery profiles (console, networking, graphical-fallback) - a guided checklist of diagnostic/repair steps with pass/fail state - snapshot & restore of user/system config files (dotfiles, fstab, network configs) to/from a recovery partition - boot-entry inspection (via injectable backend)

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-recovery](https://github.com/AaryanSinghChauhan09/SigmaOS-recovery)

## See Also

- [Registry entry](Component-SigmaOS-recovery.md)
- [Sub-wiki home](SigmaOS-recovery/Home)
- [SigmaOS Home](Home)
