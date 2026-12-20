# SigmaOS-doctor

System diagnostics for SigmaOS — one command that checks the health of
the whole system and prints plain-language results with safe next steps.

## Overview

`sigmaos-doctor` is the first tool to reach for when something feels
off: a black screen, no audio, failed updates, or a fresh install that
needs validation. It runs read-only checks and never changes system
state.

## Usage

```bash
sigmaos-doctor          # run all checks
sigmaos-doctor --help   # show usage
```

## Checks performed

| Section | What it verifies |
|---------|------------------|
| Identity | `/etc/os-release`, live ISO detection |
| Boot / Session | user context, session environment |
| Display / Desktop | compositor, Hyprland, portals |
| Network | connectivity, DNS, default route |
| Audio | PipeWire / WirePlumber services |
| Storage | disk usage, filesystem type |
| Updates / Packages | pending package updates |
| Security | secure boot, `/etc/shadow` perms, firewall |

## Exit codes

- `0` — all checks passed
- `1` — warnings present (review `[WARN]` items)
- `2` — failures found (review `[FAIL]` items)

## See Also
- [Registry entry](Component-SigmaOS-doctor)

- [SigmaOS-update-system](SigmaOS-update-system)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver)
- [SigmaOS-luks](SigmaOS-luks)
- [SigmaOS-tpm](SigmaOS-tpm)
