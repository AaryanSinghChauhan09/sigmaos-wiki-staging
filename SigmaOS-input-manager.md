# SigmaOS-input-manager

Input device manager for keyboard, mouse, touchpad configuration.

## Overview

SigmaOS-input-manager provides comprehensive input device management for SigmaOS, supporting keyboards, mice, touchpads, trackpoints, and tablets with driver configuration, settings management, and device detection.

## Features

- **Device Management**: Add, remove, list input devices
- **Device Types**: Keyboard, mouse, touchpad, trackpoint, tablet
- **Driver Configuration**: Set and manage device drivers
- **Settings Management**: Configure device-specific settings (DPI, sensitivity, etc.)
- **Default Assignment**: Set default keyboard, mouse, touchpad
- **Device Control**: Enable/disable devices
- **Device Detection**: Auto-detect connected input devices
- **Persistent State**: JSON-based state management

## Usage

```bash
# Add a keyboard
sigmaos-input-manager add "Built-in Keyboard" keyboard

# Add a mouse
sigmaos-input-manager add "USB Mouse" mouse

# List all devices
sigmaos-input-manager list

# List devices by type
sigmaos-input-manager list-by-type keyboard

# Set default keyboard
sigmaos-input-manager set-default-keyboard <device-id>

# Set device driver
sigmaos-input-manager set-driver <device-id> evdev

# Set device setting
sigmaos-input-manager set-setting <device-id> dpi 1600

# Enable device
sigmaos-input-manager enable <device-id>

# Disable device
sigmaos-input-manager disable <device-id>

# Detect devices
sigmaos-input-manager detect
```

## Architecture

- **Rust Implementation**: Memory-safe, high-performance
- **State Management**: JSON persistence in state directory
- **Type Safety**: Strongly-typed device types and settings
- **Error Handling**: Comprehensive error types
- **Testing**: Unit tests for all functionality

## Dependencies

- Related components: SigmaOS-kernel, SigmaOS-power-manager, SigmaOS-display-manager
- System integration: Input subsystem, device drivers

## Development

```bash
cargo build
cargo test
```

## Future Enhancements

- Hardware abstraction layer integration
- Advanced device hotplug support
- Per-device profile management
- Gesture recognition
- Accessibility features integration

## See Also

- [Registry entry](Component-SigmaOS-input-manager.md)
- [Sub-wiki home](SigmaOS-input-manager/Home)
- [SigmaOS Home](Home)
