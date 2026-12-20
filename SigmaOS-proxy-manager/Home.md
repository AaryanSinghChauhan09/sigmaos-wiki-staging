# SigmaOS-proxy-manager

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component proxy-manager — System proxy configuration

## Usage
```bash
sigmaos-proxy-manager add <id> <host> <port> [kind]
sigmaos-proxy-manager remove <id>
sigmaos-proxy-manager list
sigmaos-proxy-manager set-system <proxy-id>
sigmaos-proxy-manager set-app <app-id> <proxy-id>
sigmaos-proxy-manager path
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-proxy-manager)
- [Full component guide](../SigmaOS-proxy-manager)

