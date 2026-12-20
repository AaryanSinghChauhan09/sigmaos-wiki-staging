# SigmaOS-timesync

Time synchronization and NTP management for SigmaOS.

## Features

- **NTP Servers**: Configure multiple NTP servers with priority
- **Time Sources**: Local hardware RTC, GPS, NTP, manual
- **Sync Status**: Last sync time, offset, server status
- **Auto-Sync**: Enable/disable periodic synchronization
- **Drift Correction**: Compensate for clock drift
- **Leap Seconds**: Handle leap second announcements
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/timesync.json`

## CLI

```
sigmaos-timesync add-server <url> [priority]
sigmaos-timesync remove-server <url>
sigmaos-timesync list-servers
sigmaos-timesync sync
sigmaos-timesync status
sigmaos-timesync auto-sync [true|false]
sigmaos-timesync drift-correction [true|false]
sigmaos-timesync set-source <type>
sigmaos-timesync path
```

## See Also
- [Registry entry](Component-SigmaOS-timesync)

- [SigmaOS-system-clock](https://github.com/AaryanSinghChauhan09/SigmaOS-system-clock)
- [SigmaOS-hardware-clock](https://github.com/AaryanSinghChauhan09/SigmaOS-hardware-clock)
- [SigmaOS-systemd-timesyncd](https://github.com/AaryanSinghChauhan09/SigmaOS-systemd-timesyncd)
