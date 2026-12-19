# SigmaOS-chsh

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component chsh — chsh(1)-compatible login shell changer

## Usage
```bash
chsh [-s SHELL] [-R CHROOT_DIR] [LOGIN]
chsh -l   # (not supported by this port; use /etc/shells)
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](../Component-SigmaOS-chsh.md)
- [SigmaOS Home](../Home)
