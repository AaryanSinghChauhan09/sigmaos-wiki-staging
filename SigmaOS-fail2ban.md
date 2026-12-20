# SigmaOS-fail2ban

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component fail2ban — SigmaOS fail2ban-inspired intrusion prevention system with log monitoring and IP blocking

## Features
- Log file monitoring with regex pattern matching
- Configurable jails with retry limits and ban times
- Automatic IP blocking and unblocking
- Per-jail configuration (max retries, find time, ban time)
- Status reporting and ban listing

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](Component-SigmaOS-fail2ban)
- [SigmaOS-pf-firewall](https://github.com/AaryanSinghChauhan09/SigmaOS-pf-firewall)
- [SigmaOS-security-hardening](https://github.com/AaryanSinghChauhan09/SigmaOS-security-hardening)
- [SigmaOS-audit-log](https://github.com/AaryanSinghChauhan09/SigmaOS-audit-log)
