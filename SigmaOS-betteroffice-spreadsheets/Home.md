# SigmaOS-betteroffice-spreadsheets

> SigmaOS-betteroffice-spreadsheets

## Status

- **Component**: SigmaOS-betteroffice-spreadsheets
- **State**: Implemented — source code present
- **Source**: https://github.com/AaryanSinghChauhan09/SigmaOS-betteroffice-spreadsheets

## Overview

**SigmaOS BetterOffice — Spreadsheet component**

Part of [SigmaOS](https://github.com/AaryanSinghChauhan09/Sigma).

## See Also
- [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO) — the shipping Arch-based distribution image
- [sigmaos-wiki-staging](https://github.com/AaryanSinghChauhan09/sigmaos-wiki-staging) — centralized wiki planning repository
- [Registry entry](../Component-SigmaOS-betteroffice-spreadsheets)
- [Full component guide](../SigmaOS-betteroffice-spreadsheets)
- [SigmaOS Home](../Home)

## Commands

Launcher CLI that detects the best available backing application
(candidates: libreoffice, gnumeric, onlyoffice-desktopeditors) and runs it.

| Command | Description |
|---|---|
| `betteroffice-sheets list` | List candidate applications and install status |
| `betteroffice-sheets status` | Detection status (exit 1 if none found) |
| `betteroffice-sheets launch [app]` | Launch first available app, or a named one; args after `--` pass through |
