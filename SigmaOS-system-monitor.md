# SigmaOS-system-monitor

SigmaOS system monitoring component for tracking system resources and events.

## Overview

SigmaOS-system-monitor provides system monitoring capabilities for SigmaOS, including CPU, memory, disk, network, and temperature monitoring. It supports process tracking, resource usage metrics, and event logging.

## Features

- **Resource Monitoring**: CPU, memory, disk, network, temperature
- **Process Tracking**: Process state, CPU/memory usage, priority, threads
- **Network Stats**: Bytes sent/received, packets sent/received
- **Disk Info**: Device, mount point, file system, usage, I/O rates
- **Memory Info**: Total, used, free, available, cached, buffers, swap
- **CPU Cores**: Per-core usage, frequency, temperature
- **Load Average**: 1, 5, and 15-minute load averages
- **Process Management**: List, sort, filter, kill processes
- **Event Logging**: System events with timestamps
- **Custom Monitors**: Add custom monitoring points

## Architecture

The component follows SigmaOS conventions:
- Rust implementation with `#![forbid(unsafe_code)]`
- Multiple modules: sigmasystemmonitor.rs, system_monitor.rs
- Serde/serde_json for serialization
- Chrono for timestamps
- Comprehensive unit tests (21 tests)
- CLI with 7 commands

## CLI Commands

```
sigmaos-system-monitor add-monitor <id> <name> <kind> <detail>
sigmaos-system-monitor list-monitors
sigmaos-system-monitor get-monitor <id>
sigmaos-system-monitor add-event <id> <subject> <detail> <timestamp>
sigmaos-system-monitor list-events
sigmaos-system-monitor get-event <id>
sigmaos-system-monitor status
```

## Data Structures

- **Process**: PID, name, state, CPU/memory usage, user, priority, threads, command
- **CPUCore**: ID, usage percent, frequency, temperature
- **MemoryInfo**: Total, used, free, available, cached, buffers, swap
- **DiskInfo**: Device, mount point, file system, total/used/free, I/O rates
- **NetworkInterface**: Name, bytes sent/received, packets sent/received, rates
- **Monitor**: ID, name, kind, detail
- **Event**: ID, subject, detail, timestamp

## Usage Example

```bash
# Add a custom monitor
sigmaos-system-monitor add-monitor cpu-temp CPU Temperature "CPU temperature monitoring"

# List all monitors
sigmaos-system-monitor list-monitors

# Add a system event
sigmaos-system-monitor add-event boot-start System Boot "System started" 1234567890

# Show status
sigmaos-system-monitor status
```

## Development

```bash
cargo build
cargo test
```

## License

Apache-2.0

## See Also

- [Registry entry](Component-SigmaOS-system-monitor.md)
- [Sub-wiki home](SigmaOS-system-monitor/Home)
- [SigmaOS Home](Home)
