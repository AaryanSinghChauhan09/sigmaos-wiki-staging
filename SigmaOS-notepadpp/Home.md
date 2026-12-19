# SigmaOS-notepadpp

Launcher for Notepad++ on SigmaOS.

## Overview

`sigmaos-notepadpp` detects the best available Notepad++ binary
(`notepad-plus-plus`, `notepadpp`, `notepad++`) and launches it.

- **Category**: tools
- **Language**: Rust (`#![forbid(unsafe_code)]`)
- **License**: GPL-3.0-or-later

## Commands

| Command | Description |
|---|---|
| `sigmaos-notepadpp list` | List candidate applications and install status |
| `sigmaos-notepadpp status` | Detection status (exit 1 if none found) |
| `sigmaos-notepadpp launch` | Launch Notepad++; args after `--` pass through |

## Links

- Repository: [AaryanSinghChauhan09/SigmaOS-notepadpp](https://github.com/AaryanSinghChauhan09/SigmaOS-notepadpp)

## See Also

- [Registry entry](../Component-SigmaOS-notepadpp.md)
- [SigmaOS Home](../Home)
