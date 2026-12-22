# SigmaOS-seccomp

- Full component guide: [SigmaOS-seccomp](../SigmaOS-seccomp)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Seccomp syscall filter profile management

## Usage
```bash
sigmaos-seccomp profiles
sigmaos-seccomp add <name> <arch> <default>
sigmaos-seccomp remove <name>
sigmaos-seccomp get <name>
sigmaos-seccomp allow <name> <nr>
sigmaos-seccomp block <name> <nr>
sigmaos-seccomp errno <name> <nr> <code>
sigmaos-seccomp eval <name> <nr>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
