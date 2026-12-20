# SigmaOS-wget

HTTP downloader for SigmaOS.

## Overview

`sigmaos-wget` wraps the best available download backend (curl, then wget)
with a SigmaOS-native CLI. Only `http://` and `https://` URLs are accepted;
`--fail`, `--show-error`, and redirect following are always enabled.

- **Category**: networking
- **Language**: Rust (`#![forbid(unsafe_code)]`)
- **License**: GPL-3.0-or-later

## Commands

| Command | Description |
|---|---|
| `sigmaos_wget fetch <url> [-O file] [--dir dir]` | Download a URL |
| `sigmaos_wget which` | Show the selected backend path |
| `sigmaos_wget doctor` | Check backend availability |

## Links

- Repository: [AaryanSinghChauhan09/SigmaOS-wget](https://github.com/AaryanSinghChauhan09/SigmaOS-wget)

## See Also
- [Registry entry](../Component-SigmaOS-wget)
- [Full component guide](../SigmaOS-wget)
- [SigmaOS Home](../Home)
