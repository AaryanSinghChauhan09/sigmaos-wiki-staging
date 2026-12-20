# SigmaOS-netcat

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component netcat — SigmaOS netcat-inspired network diagnostics tool with TCP/UDP connections and data transfer

## Features
- TCP client and server modes
- Configurable host and port
- Async/await with tokio
- Data transfer support
- Verbose logging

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
- [Registry entry](Component-SigmaOS-netcat)
- [SigmaOS-nmap](https://github.com/AaryanSinghChauhan09/SigmaOS-nmap)
- [SigmaOS-pf-firewall](https://github.com/AaryanSinghChauhan09/SigmaOS-pf-firewall)
- [SigmaOS-network-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-network-manager)
