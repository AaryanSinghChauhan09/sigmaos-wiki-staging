# SigmaOS-betteroffice-slides

> SigmaOS-betteroffice-slides

## Status

- **Component**: SigmaOS-betteroffice-slides
- **State**: Implemented — source code present
- **Source**: https://github.com/AaryanSinghChauhan09/SigmaOS-betteroffice-slides

## Overview

**SigmaOS BetterOffice — Presentation slides component**

Part of [SigmaOS](https://github.com/AaryanSinghChauhan09/Sigma).

## See Also
- [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO) — the shipping Arch-based distribution image
- [sigmaos-wiki-staging](https://github.com/AaryanSinghChauhan09/sigmaos-wiki-staging) — centralized wiki planning repository
- [Registry entry](../Component-SigmaOS-betteroffice-slides)
- [Full component guide](../SigmaOS-betteroffice-slides)
- [SigmaOS Home](../Home)

## Commands

Launcher CLI that detects the best available backing application
(candidates: libreoffice, onlyoffice-desktopeditors) and runs it.

| Command | Description |
|---|---|
| `betteroffice-slides list` | List candidate applications and install status |
| `betteroffice-slides status` | Detection status (exit 1 if none found) |
| `betteroffice-slides launch [app]` | Launch first available app, or a named one; args after `--` pass through |
