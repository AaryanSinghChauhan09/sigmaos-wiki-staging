# SigmaOS-dns-manager

DNS resolver configuration and caching for SigmaOS.

## Features

## Features
- Priority-ordered upstream servers
- Transports: plain/DoT/DoH/DoQ
- Per-server stats: queries, failures, latency
- TTL-aware cache with hit/miss tracking, eviction
- Search domains, DNSSEC toggle
- JSON persistence: `$XDG_STATE_HOME/sigmaos/dns-manager.json`

## CLI
`servers` `add-server` `remove-server` `resolve` `cache` `flush` `search-domain` `stats` `path`

## See Also

- [SigmaOS Home](./Home)
