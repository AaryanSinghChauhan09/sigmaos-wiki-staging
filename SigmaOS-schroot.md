# SigmaOS-schroot

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component schroot — schroot-compatible chroot config model: schroot.conf [group] sections + chroot.d/*.conf parsing, typed fields (type/location/users/groups/root-users/run-scripts/scripts), user access resolution

## Usage
```bash
schroot list                       # all configured chroots
schroot show NAME                  # one config
schroot allowed USER               # chroots USER may enter
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-schroot](https://github.com/AaryanSinghChauhan09/SigmaOS-schroot)

## See Also

- [Registry entry](Component-SigmaOS-schroot.md)
- [Sub-wiki home](SigmaOS-schroot/Home)
- [SigmaOS Home](Home)
