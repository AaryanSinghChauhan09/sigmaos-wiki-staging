# SigmaOS-dpkg-buildflags

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-buildflags — dpkg-buildflags-compatible build flags query/export tool + .deb overlay packaging

## Usage
```bash
sigmaos-dpkg-buildflags --dump                 # all flags KEY=value
sigmaos-dpkg-buildflags --get CFLAGS           # single flag
sigmaos-dpkg-buildflags --origin CFLAGS        # vendor|system|user|env
sigmaos-dpkg-buildflags --status               # full status report
sigmaos-dpkg-buildflags --query                # deb822 format
sigmaos-dpkg-buildflags --query-features hardening
sigmaos-dpkg-buildflags --list                 # supported flag names
sigmaos-dpkg-buildflags --export=sh|make|cmdline|configure
```

## Debian parity

Faithful Rust port of the reference `dpkg-buildflags` 1.22.6 tool and its
`Dpkg::BuildFlags` / `Dpkg::BuildOptions` / `Dpkg::BuildEnv` / vendor /
`Dpkg::Arch` behavior.

- Commands: `--get`, `--origin`, `--status`, `--query`,
  `--query-features`, `--list`, `--export=sh|make|cmdline|configure`,
  `--dump`, `--help`, `--version`.
- Vendor defaults and hooks for Debian, Ubuntu, Devuan, and Default;
  `DEB_VENDOR`, `DEB_BUILD_OPTIONS`, `DEB_BUILD_MAINT_OPTIONS`,
  `DEB_BUILD_PATH`, `DEB_BUILD_DEBUGPATH`, `DEB_HOST_ARCH`, and per-flag
  `DEB_<FLAG>_{SET,STRIP,APPEND,PREPEND}` / `..._MAINT_*` overrides.
- `buildflags.conf` parsing preserves perl diagnostics, including
  unknown-flag and malformed-line warnings.
- Replicates perl IO edge cases: a directory used as `buildflags.conf`
  is treated as empty (open succeeds, read hits `EISDIR`, unchecked
  `close` is ignored); errno messages use `strerror` wording.
- Differential-verified: **100/100 scenarios byte-identical** vs real
  `dpkg-buildflags` 1.22.6 across commands, options, environment,
  vendor, malformed config, changelog, and I/O-error cases.

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-buildflags](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-buildflags)

## See Also

- [Registry entry](Component-SigmaOS-dpkg-buildflags.md)
- [Sub-wiki home](SigmaOS-dpkg-buildflags/Home)
- [SigmaOS Home](Home)
