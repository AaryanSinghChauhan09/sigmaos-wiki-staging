# SigmaOS-debtags

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component debtags — debtags(1)-compatible package tag database + .deb overlay packaging

## Usage
```bash
debtags tag ls                  # all tags
debtags tag ls use::web         # tags under a prefix
debtags tag show implemented-in::rust
debtags tag show --no-subtags editor
debtags search browser
debtags stats
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-debtags](https://github.com/AaryanSinghChauhan09/SigmaOS-debtags)

## See Also

- [Registry entry](Component-SigmaOS-debtags.md)
- [Sub-wiki home](SigmaOS-debtags/Home)
- [SigmaOS Home](Home)
