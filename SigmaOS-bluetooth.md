# SigmaOS-bluetooth

SigmaOS bluetooth manager for device pairing and connection management.

## Overview

SigmaOS-bluetooth provides comprehensive bluetooth device management for SigmaOS, supporting device pairing, connection management, and various bluetooth device types.

## Features

- **Device Types**: Keyboard, Mouse, Headset, Speaker, Phone, Tablet, Computer, IoT, Custom
- **Connection Status**: Disconnected, Connecting, Connected, Disconnecting, Pairing, Paired
- **Device Management**: Add, remove, pair, unpair, connect, disconnect devices
- **MAC Validation**: Validate MAC address format
- **Battery Tracking**: Track device battery level
- **RSSI Tracking**: Track signal strength
- **Discoverable Mode**: Enable/disable device discoverability
- **Pairable Mode**: Enable/disable device pairing
- **Device Filtering**: Filter by type, paired status, connected status
- **JSON Persistence**: State saved to `~/.local/state/sigmaos/bluetooth.json`

## Architecture

The component follows SigmaOS conventions:
- Rust implementation with `#![forbid(unsafe_code)]`
- Serde/serde_json for serialization
- Chrono for timestamps
- Thiserror for error handling
- JSON-based state persistence
- Comprehensive unit tests (10 tests)
- CLI with 16+ commands

## CLI Commands

```
sigmaos-bluetooth add <name> <mac> <type>
sigmaos-bluetooth remove <id>
sigmaos-bluetooth list
sigmaos-bluetooth list-paired
sigmaos-bluetooth list-connected
sigmaos-bluetooth list-by-type <type>
sigmaos-bluetooth pair <id>
sigmaos-bluetooth unpair <id>
sigmaos-bluetooth connect <id>
sigmaos-bluetooth disconnect <id>
sigmaos-bluetooth enable
sigmaos-bluetooth disable
sigmaos-bluetooth enable-discoverable
sigmaos-bluetooth disable-discoverable
sigmaos-bluetooth enable-pairable
sigmaos-bluetooth disable-pairable
sigmaos-bluetooth status
```

## Data Structures

- **DeviceType**: Keyboard, Mouse, Headset, Speaker, Phone, Tablet, Computer, IoT, Custom
- **ConnectionStatus**: Disconnected, Connecting, Connected, Disconnecting, Pairing, Paired
- **BluetoothDevice**: ID, name, MAC, type, paired, trusted, connected, status, battery, RSSI, timestamps
- **BluetoothConfig**: Enabled, discoverable, pairable, devices map, timestamps
- **BluetoothManager**: Config and config path

## Usage Example

```bash
# Add a keyboard
sigmaos-bluetooth add "My Keyboard" AA:BB:CC:DD:EE:FF keyboard

# Pair the device
sigmaos-bluetooth pair bt-1234567890-123456789

# Connect the device
sigmaos-bluetooth connect bt-1234567890-123456789

# List connected devices
sigmaos-bluetooth list-connected

# Enable discoverable mode
sigmaos-bluetooth enable-discoverable
```

## Development

```bash
cargo build
cargo test
```

## License

GPL-3.0-or-later

## See Also

- [Registry entry](Component-SigmaOS-bluetooth.md)
- [Sub-wiki home](SigmaOS-bluetooth/Home)
- [SigmaOS Home](Home)
