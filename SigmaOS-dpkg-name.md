# SigmaOS-dpkg-name

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dpkg-name — dpkg-name-compatible .deb/.udeb renamer to the underscores convention + .deb overlay packaging

## Usage
```bash
dpkg-name [<option>…] <file>…
  -a, --no-architecture    no architecture part in filename
  -o, --overwrite          overwrite if file exists
  -k, --symlink            create a symlink instead of moving
  -s, --subdir [dir]       move file into subdirectory
  -c, --create-dir         create target directory if missing
  -?, --help               show this help message
  -v, --version            show the version
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](Component-SigmaOS-dpkg-name)
- [SigmaOS-dpkg-scan](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-scan)
- [SigmaOS-dpkg-architecture](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-architecture)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-dpkg-name](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-name)
