# SigmaOS-netcat

- Full component guide: [SigmaOS-netcat](../SigmaOS-netcat)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component netcat — SigmaOS netcat-inspired network diagnostics tool with TCP/UDP connections and data transfer

## Usage
```bash
sigmaos-netcat listen <port>           # Listen on port
sigmaos-netcat connect <host> <port>  # Connect to host:port
sigmaos-netcat status                # Show scanner status
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [Registry entry](../Component-SigmaOS-netcat.md)
- [SigmaOS Home](../Home)
