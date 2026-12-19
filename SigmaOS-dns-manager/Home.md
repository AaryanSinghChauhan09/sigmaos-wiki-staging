# SigmaOS-dns-manager

- Full component guide: [SigmaOS-dns-manager](../SigmaOS-dns-manager)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component dns-manager — DNS resolver configuration and caching

## Usage
```bash
sigmaos-dns-manager servers
sigmaos-dns-manager add-server <addr> <plain|dot|doh|doq>
sigmaos-dns-manager remove-server <addr>
sigmaos-dns-manager resolve <name> <type>
sigmaos-dns-manager cache <name> <type> <ttl> <data...>
sigmaos-dns-manager flush
sigmaos-dns-manager search-domain <domain>
sigmaos-dns-manager stats
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
