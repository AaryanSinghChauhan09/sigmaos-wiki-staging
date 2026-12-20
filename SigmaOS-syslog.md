# SigmaOS-syslog

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component syslog — SigmaOS system logging daemon with severity levels and facility codes

## Features
- Severity levels (Emergency, Alert, Critical, Error, Warning, Notice, Info, Debug)
- Facility codes (Kernel, User, Daemon, Auth, Syslog, Local0-7)
- Timestamped log entries
- Process and PID tracking
- RFC 3164 syslog format output
- Configurable log rotation

## Usage
```bash
sigmaos-syslog log <severity> <facility> <process> <pid> <message>
sigmaos-syslog status
```

## Example
```bash
sigmaos-syslog log info daemon sigmaos-syslog 1 "system started"
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](Component-SigmaOS-syslog)
- [SigmaOS-audit-log](https://github.com/AaryanSinghChauhan09/SigmaOS-audit-log)
- [SigmaOS-logrotate](https://github.com/AaryanSinghChauhan09/SigmaOS-logrotate)
- [SigmaOS-system-logger](https://github.com/AaryanSinghChauhan09/SigmaOS-system-logger)
