# SigmaOS-betteroffice-documents

> SigmaOS-betteroffice-documents

## Status

- **Component**: SigmaOS-betteroffice-documents
- **State**: Implemented — source code present
- **Source**: https://github.com/AaryanSinghChauhan09/SigmaOS-betteroffice-documents

## Overview

**SigmaOS BetterOffice — Document editor component**

Part of [SigmaOS](https://github.com/AaryanSinghChauhan09/Sigma).

## See Also
- [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO) — the shipping Arch-based distribution image
- [sigmaos-wiki-staging](https://github.com/AaryanSinghChauhan09/sigmaos-wiki-staging) — centralized wiki planning repository
- [Registry entry](../Component-SigmaOS-betteroffice-documents)
- [Full component guide](../SigmaOS-betteroffice-documents)
- [SigmaOS Home](../Home)

## Commands

Launcher CLI that detects the best available backing application
(candidates: libreoffice, onlyoffice-desktopeditors, abiword) and runs it.

| Command | Description |
|---|---|
| `betteroffice-docs list` | List candidate applications and install status |
| `betteroffice-docs status` | Detection status (exit 1 if none found) |
| `betteroffice-docs launch [app]` | Launch first available app, or a named one; args after `--` pass through |
