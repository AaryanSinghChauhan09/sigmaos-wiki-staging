# SigmaOS-betteroffice-diagrams

> SigmaOS-betteroffice-diagrams

## Status

- **Component**: SigmaOS-betteroffice-diagrams
- **State**: Implemented — source code present
- **Source**: https://github.com/AaryanSinghChauhan09/SigmaOS-betteroffice-diagrams

## Overview

**SigmaOS BetterOffice — Diagramming component**

Part of [SigmaOS](https://github.com/AaryanSinghChauhan09/Sigma).

## See Also
- [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO) — the shipping Arch-based distribution image
- [sigmaos-wiki-staging](https://github.com/AaryanSinghChauhan09/sigmaos-wiki-staging) — centralized wiki planning repository
- [Registry entry](../Component-SigmaOS-betteroffice-diagrams)
- [Full component guide](../SigmaOS-betteroffice-diagrams)
- [SigmaOS Home](../Home)

## Commands

Launcher CLI that detects the best available backing application
(candidates: drawio, inkscape, libreoffice) and runs it.

| Command | Description |
|---|---|
| `betteroffice-diagrams list` | List candidate applications and install status |
| `betteroffice-diagrams status` | Detection status (exit 1 if none found) |
| `betteroffice-diagrams launch [app]` | Launch first available app, or a named one; args after `--` pass through |
