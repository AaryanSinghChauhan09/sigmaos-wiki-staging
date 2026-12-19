# SigmaOS-service-discovery

SigmaOS service discovery component for mDNS/zeroconf service registration and discovery.

## Overview

SigmaOS-service-discovery provides comprehensive service discovery capabilities for SigmaOS, enabling automatic discovery of services on the local network using mDNS (multicast DNS) and zeroconf protocols.

## Features

- **Service Types**: HTTP, HTTPS, FTP, SSH, Printer, FileSharing, MediaServer, Custom
- **Service Registration**: Register services with name, type, host, port
- **Service Discovery**: Discover services on the local network
- **mDNS Support**: Enable/disable mDNS for service discovery
- **Broadcast Support**: Enable/disable broadcast discovery
- **Service Status**: Track service status (Online, Offline, Degraded, Unknown)
- **TXT Records**: Add metadata to services via TXT records
- **Priority/Weight**: Configure service priority and weight for load balancing
- **TTL**: Configure time-to-live for service announcements
- **JSON Persistence**: State saved to `~/.local/state/sigmaos/discovery.json`

## Architecture

The component follows SigmaOS conventions:
- Rust implementation with `#![forbid(unsafe_code)]`
- Serde/serde_json for serialization
- Chrono for timestamps
- Thiserror for error handling
- JSON-based state persistence
- Comprehensive unit tests (11 tests)
- CLI with 15+ commands

## CLI Commands

```
sigmaos-service-discovery register <name> <type> <host> <port>
sigmaos-service-discovery unregister <id>
sigmaos-service-discovery list
sigmaos-service-discovery list-by-type <type>
sigmaos-service-discovery list-online
sigmaos-service-discovery discover
sigmaos-service-discovery list-discovered
sigmaos-service-discovery list-discovered-by-type <type>
sigmaos-service-discovery clear-discovered
sigmaos-service-discovery enable
sigmaos-service-discovery disable
sigmaos-service-discovery enable-mdns
sigmaos-service-discovery disable-mdns
sigmaos-service-discovery enable-broadcast
sigmaos-service-discovery disable-broadcast
sigmaos-service-discovery status
```

## Service Types

- `_http._tcp` - HTTP services
- `_https._tcp` - HTTPS services
- `_ftp._tcp` - FTP services
- `_ssh._tcp` - SSH services
- `_ipp._tcp` - Printer services
- `_smb._tcp` - File sharing services
- `_daap._tcp` - Media server services
- Custom service types supported

## Usage Example

```bash
# Register a web server
sigmaos-service-discovery register "My Web Server" _http._tcp webserver.local 80

# Discover services on the network
sigmaos-service-discovery discover

# List discovered services
sigmaos-service-discovery list-discovered

# Enable mDNS
sigmaos-service-discovery enable-mdns
```

## Development

```bash
cargo build
cargo test
```

## License

GPL-3.0-or-later

## See Also

- [Registry entry](Component-SigmaOS-service-discovery.md)
- [Sub-wiki home](SigmaOS-service-discovery/Home)
- [SigmaOS Home](Home)
