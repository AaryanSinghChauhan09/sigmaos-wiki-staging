# SigmaOS-timesync

Time synchronization service (NTP-style) for SigmaOS.

## Features

## Features
- Server pools: primary/secondary/fallback with preference ordering
- Poll interval, drift tracking, average offset
- Step vs slew correction policies
- IANA timezone tracking
- JSON persistence: `$XDG_STATE_HOME/sigmaos/timesync.json`

## CLI
`status` `servers` `add-server` `remove-server` `sync` `fail` `set-interval` `set-timezone` `set-policy` `enable` `disable` `path`

## See Also

- [SigmaOS Home](./Home)
