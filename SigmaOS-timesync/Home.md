# SigmaOS-timesync

- Full component guide: [SigmaOS-timesync](../SigmaOS-timesync)

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component timesync — Time synchronization service (NTP-style)

## Usage
```bash
sigmaos-timesync status
sigmaos-timesync servers
sigmaos-timesync add-server <host> [pool]
sigmaos-timesync remove-server <host>
sigmaos-timesync sync            # force a sync cycle
sigmaos-timesync set-interval <seconds>
sigmaos-timesync set-timezone <iana-name>
sigmaos-timesync set-policy <step|slew>
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
