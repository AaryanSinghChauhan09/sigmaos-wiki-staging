# SigmaOS-debian-distro-info

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component debian-distro-info — debian-distro-info-compatible Debian release database query tool + .deb overlay packaging

## Usage
```bash
debian-distro-info [options]
  --date=DATE        date for calculating the version (default: today)
  --series=SERIES    series to calculate the version for
  -y[MILESTONE]      additionally, display days until milestone
      --days=[MILESTONE] (created, release, eol, eol-lts, eol-elts)
      --alias=DIST   print the alias relative to the given codename
  -a/--all  -d/--devel  -t/--testing  -s/--stable  -o/--oldstable
      --supported  -l/--lts  -e/--elts  --unsupported
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-debian-distro-info)
- [Full component guide](../SigmaOS-debian-distro-info)

