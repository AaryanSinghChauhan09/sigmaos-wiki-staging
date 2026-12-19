# SigmaOS-system-profile

SigmaOS system-profile component - System profile management.

## Features

- Profile creation
- Configuration snapshots
- Profile switching
- Import/export

## Build & Test

```sh
cargo build
cargo test
```

## License

GPL-3.0-or-later

## Fallback Stack Resolution

`SystemProfile` supports a `[fallbacks]` table mapping each component to an ordered list of substitute components:

```toml
[fallbacks]
kernel = ["kernel-debian", "kernel-ubuntu", "kernel-mint"]
```

- `fallback_chain(component)` returns the declared order.
- `healthy_fallback(component)` picks the first enabled fallback whose config is readable and valid TOML.
- `resolve_with_fallbacks()` behaves like `resolve()` but substitutes unhealthy enabled components (per `doctor()`) with their first healthy fallback, tagging the substitution via `options.fallback_from`.

This implements the stable-fallback principle: when a primary component fails, the system can run on a known-stable variant (Debian, Ubuntu, Mint, Rocky, RHEL, openSUSE Slowroll, NixOS kernel packages).

## See Also

- [Registry entry](Component-SigmaOS-system-profile.md)
- [Sub-wiki home](SigmaOS-system-profile/Home)
- [SigmaOS Home](Home)
