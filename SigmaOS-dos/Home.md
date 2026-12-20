# SigmaOS-dos

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS DOS component — PC-DOS/MS-DOS/FreeDOS compatibility layer. Parses DOS executable formats (MZ .EXE, raw .COM) into structured metadata for emulation/inspection. Pure safe Rust, zero unsafe. SigmaOS component: **dos**.

## Architecture
- **Language / Runtime:** `rust` (Tier: `standard`, Stability: `active`)
- **Key Structs:** `MzHeader`
- **Key Enums:** `DosError`
- **Public Functions:** `parse_mz`

## Design Principles
- **Memory Safety:** Enforces `#![forbid(unsafe_code)]` at the crate root.
- **Fail-Fast Error Handling:** Uses typed error enums (`thiserror`) and explicit `Result` propagation without silent failures.
- **Single Responsibility & Modularity:** Scoped as an independent SigmaOS component repository with explicit contracts.
- **SOLID & Clean Code:** Follows DRY, KISS, YAGNI, defensive programming, and secure defaults.
- **Rolling Release:** Continuously integrated with no static version release tags.

## CLI Reference
- **Binary:** `sigmaos-dos`

```sh
sigmaos-dos --help
```

## Configuration
Component metadata is declared in `COMPONENT.toml`:
- `component.name` = `dos`
- `component.id` = `sigmaos-dos`
- `component.kind` = `component`
- `component.license` = `GPL-3.0-or-later`
- `component.metadata.category` = `sigmaos`
- `component.metadata.branch` = `main`
- `component.metadata.docs` = `github-wiki`

## Dependencies
Standard SigmaOS runtime environment (no external Rust crate dependencies).

## Testing
Run the test suite and linter:

```sh
cargo build
cargo test
cargo clippy -- -D warnings
cargo fmt --check
```

## Contributing
See [SigmaOS Development Guidelines](../Development-Guidelines)

## See Also
- [Registry entry](../Component-SigmaOS-dos)
- [Full component guide](../SigmaOS-dos)
- [SigmaOS Home](../Home)
