# SigmaOS-ports

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS ports — ports tree manager. Manages a SigmaOS ports collection: categorized entries with version, dependencies, and build state. JSON-backed database. SigmaOS component: **ports** — see docs/FUTURE_PLAN_DISTROS.md in the main SigmaOS repository for rationale.

## Architecture
- **Language / Runtime:** `rust` (Tier: `standard`, Stability: `active`)
- **Key Structs:** `Port`, `PortsDb`
- **Key Enums:** `PortsError`, `PortState`
- **Public Functions:** `add`, `get`, `in_category`, `list_categories`, `build_plan`

## Design Principles
- **Memory Safety:** Enforces `#![forbid(unsafe_code)]` at the crate root.
- **Fail-Fast Error Handling:** Uses typed error enums (`thiserror`) and explicit `Result` propagation without silent failures.
- **Single Responsibility & Modularity:** Scoped as an independent SigmaOS component repository with explicit contracts.
- **SOLID & Clean Code:** Follows DRY, KISS, YAGNI, defensive programming, and secure defaults.
- **Rolling Release:** Continuously integrated with no static version release tags.

## Commands

```sh
usage: sigmaos-ports <command> [args]
commands:
  add <name> <category> <version> <description> [dep,dep...] [license]
  get <name>
  category <cat>
  categories
  plan <name>                   dependency build order
  state <name> <available|building|installed|failed>
  by-state <state>
  search <query>
  path
```

## Configuration
Component metadata is declared in `COMPONENT.toml`:
- `component.name` = `ports`
- `component.id` = `sigmaos-ports`
- `component.kind` = `component`
- `component.license` = `GPL-3.0-or-later`
- `component.metadata.category` = `sigmaos`
- `component.metadata.branch` = `main`
- `component.metadata.docs` = `github-wiki`

## Dependencies
**Rust Crates (`Cargo.toml`):**
- `serde` (`1.0`)
- `serde_json` (`1.0`)
- `thiserror` (`1.0`)
- `log` (`0.4`)
- `env_logger` (`0.10`)
- `clap` (`4.0`)
- `directories` (`5.0`)

**Dev Dependencies:** `tempfile`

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
- [Registry entry](../Component-SigmaOS-ports)
- [Full component guide](../SigmaOS-ports)
- [SigmaOS Home](../Home)
