# SigmaOS-themes-loops

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
The live background loops for the built-in SigmaOS themes: a quiet version of a theme's still that keeps moving, which OWE plays in the still's place while animations are on. They ship as the `sigmaos-themes-loops` package, which installs `<theme>/<name>.mp4` here to `/usr/share/sigmaos/themes/<theme>/backgrounds/loops/<name>.mp4`.

## Architecture
- **Language / Runtime:** `multi-language` (Tier: `standard`, Stability: `active`)
- **Repository Layout:** `bin/`, `catppuccin/`, `catppuccin-latte/`, `hackerman/`, `lumon/`, `ristretto/`, `rose-pine/`, `vantablack/`, `white/`

## Design Principles
- **Single Responsibility & Modularity:** Scoped as an independent SigmaOS component repository with explicit contracts.
- **SOLID & Clean Code:** Follows DRY, KISS, YAGNI, defensive programming, and secure defaults.
- **Rolling Release:** Continuously integrated with no static version release tags.

## CLI Reference
Library / configuration component (no standalone CLI binary declared; see `src/lib.rs` or repository scripts).

## Configuration
Component metadata is declared in `COMPONENT.toml`:
- `component.name` = `themes-loops`
- `component.id` = `sigmaos-themes-loops`
- `component.kind` = `component`
- `component.license` = `GPL-3.0-or-later`
- `component.metadata.category` = `sigmaos`
- `component.metadata.branch` = `main`
- `component.metadata.docs` = `github-wiki`

## Dependencies
Standard SigmaOS runtime environment (no external Rust crate dependencies).

## Testing
Verify component integrity and scripts in the repository root:

```sh
# Check repository scripts and configuration
ls -la
```

## Contributing
See [SigmaOS Development Guidelines](../Development-Guidelines)

## See Also
- [Registry entry](../Component-SigmaOS-themes-loops)
- [Full component guide](../SigmaOS-themes-loops)
- [SigmaOS Home](../Home)
