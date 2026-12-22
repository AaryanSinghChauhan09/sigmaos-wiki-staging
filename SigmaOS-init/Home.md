# SigmaOS Init

System initialization and service/session management for SigmaOS.

## Overview

Init-system detector and unified service-command adapter for SigmaOS

## Features

- **Service model**: service states and restart policies for supervised daemons
- **Unit parsing**: systemd-style unit file structures
- **Sessions**: login session models for getty/desktop handoff
- **Timesyncd config**: NTP client configuration types

## Build & Test

```sh
cargo build && cargo test
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [SigmaOS Boot Manager](../SigmaOS-boot-manager/Home.md)
- [Registry entry](../Component-SigmaOS-init)
- [Full component guide](../SigmaOS-init)
- [SigmaOS Home](../Home)

