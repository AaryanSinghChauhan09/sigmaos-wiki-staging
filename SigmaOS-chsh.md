# SigmaOS-chsh

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component chsh — chsh(1)-compatible login shell changer: faithful shadow chsh port — -R chroot, getopt_long, /etc/shells rules, PAM auth, pwio passwd update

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

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-chsh](https://github.com/AaryanSinghChauhan09/SigmaOS-chsh)

## See Also

- [Registry entry](Component-SigmaOS-chsh.md)
- [Sub-wiki home](SigmaOS-chsh/Home)
- [SigmaOS Home](Home)
