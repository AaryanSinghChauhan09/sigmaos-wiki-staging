# SigmaOS-dpkg-shlibdeps

- Full component guide: [SigmaOS-dpkg-shlibdeps](../SigmaOS-dpkg-shlibdeps)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Faithful Rust port of upstream `dpkg-shlibdeps.pl` (dpkg 1.22.6ubuntu6.6):
ELF `DT_NEEDED` analysis, soname resolution via shlibs/symbols files and
the dpkg database, `#MINVER#` version templating, substvars output.

## Verification status
- 10 AAA CLI integration tests; clippy `-D warnings` + fmt clean.
- Differential vs Ubuntu `dpkg-shlibdeps` 1.22.6ubuntu6.6: 29/32 cases
  byte-identical (only intentional `--version` branding and perl
  hash-order debug lines differ).

## See Also
- [SigmaOS Home](../../Home)
- [Component index](../../Component-SigmaOS-dpkg-shlibdeps)
