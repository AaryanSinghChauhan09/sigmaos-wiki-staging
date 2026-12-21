# SigmaOS-dpkg-split

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-split — dpkg-split(1)-compatible .deb archive
splitter/joiner: `-s`/`-j`/`-I`/`-a`/`-l`/`-d`, depot accumulation,
`--partsize`/`--msdos` + `.deb` overlay packaging.

Faithful port of the reference `dpkg-split` (dpkg 1.22.6, C rewrite):
byte-faithful argv parsing (non-UTF-8 filenames), strtol-exact
`--partsize` validation, streaming split/join progress output, C
`dirname`/`basename` path handling, and the reference's in-place
`clean_msdos_filename` quirk (rejected bytes advance the source by two
and leave stale buffer bytes — reproduced exactly). Differential-verified
against the real binary across ~180 scenarios (stdout/stderr/rc +
generated part bytes).

## Usage
```bash
dpkg-split -s [-S kibs] [-a arch] [--msdos] [-o prefix] file.deb
dpkg-split -j [-o output.deb] part.1ofN.deb part.2ofN.deb ...
dpkg-split -I part.1ofN.deb ...        # part descriptor info
dpkg-split -a [-d depotdir] [-o out] part.NofM.deb   # auto accumulate
dpkg-split -l [-d depotdir]            # list unmatched depot parts
dpkg-split -d [-d depotdir] [pkg...]   # discard depot parts
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS-dpkg](../SigmaOS-dpkg/Home)
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-dpkg-split)
- [Full component guide](../SigmaOS-dpkg-split)

