# SigmaOS-dpkg-buildpackage

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-buildpackage — dpkg-buildpackage-compatible Debian package build orchestrator (-b/-S/-A/-B) + .deb overlay packaging

## Build & Test
```sh
cargo build
cargo test
```

## Verification

60/60 differential scenarios byte-identical vs real
dpkg-buildpackage 1.22.6 (stdout/stderr/rc + artifact trees:
.deb/.dsc/.changes/.buildinfo/source tarballs) — option parsing,
--build type matrix, signing backends, --sanitize-env (vendor umask
022 + LC_COLLATE), env-var handling. Remaining diffs are documented
nondeterminism only (PGP armor timestamps, Build-Date wall clock).

## See Also
- [Registry entry](../Component-SigmaOS-dpkg-buildpackage.md)
- [SigmaOS Home](../Home)
