# SigmaOS-fail2ban

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component fail2ban — SigmaOS fail2ban-inspired intrusion prevention system with log monitoring and IP blocking

## Usage
```bash
sigmaos-fail2ban status          # Show current status
sigmaos-fail2ban scan            # Scan all enabled jails
sigmaos-fail2ban ban <ip> <jail> # Manually ban an IP
sigmaos-fail2ban unban <ip>      # Unban an IP
sigmaos-fail2ban list-bans       # List all active bans
sigmaos-fail2ban check-expired   # Unban expired bans
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-fail2ban)
- [Full component guide](../SigmaOS-fail2ban)

