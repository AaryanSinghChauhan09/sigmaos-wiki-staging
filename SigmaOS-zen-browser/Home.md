# SigmaOS-zen-browser

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
`SigmaOS-zen-browser` is a modular component of the SigmaOS operating system providing `zen-browser` functionality.

## Architecture
- **Language / Runtime:** `multi-language` (Tier: `standard`, Stability: `active`)
- **Repository Layout:** `src/`

## Design Principles
- **Single Responsibility & Modularity:** Scoped as an independent SigmaOS component repository with explicit contracts.
- **SOLID & Clean Code:** Follows DRY, KISS, YAGNI, defensive programming, and secure defaults.
- **Rolling Release:** Continuously integrated with no static version release tags.

## Commands

```sh
usage: sigmaos-zen-browser <command> [args]
commands:
  list                              list profiles
  show <profile>                    show profile details
  workspace <profile> <id> <name> <icon> [url...]   add/update a workspace
  pin <profile> <ws-id> <url>       pin a URL to a workspace
  theme <profile> <accent> [compact|full] [left|right] [opaque|transparent]
  split <profile> <on|off>          toggle split view
  export <profile>                  export workspaces JSON
  args <profile>                    build launch arguments
  validate <profile>                validate profile
```

## Configuration
Component metadata is declared in `COMPONENT.toml`:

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
- [Registry entry](../Component-SigmaOS-zen-browser)
- [Full component guide](../SigmaOS-zen-browser)
- [SigmaOS Home](../Home)
