# SigmaOS-battery-manager

Battery and power management for SigmaOS.

## Features

- **Battery Tracking**: Multiple battery support with charge level, voltage, temperature
- **Status**: Charging, discharging, full, unknown
- **Health Metrics**: Capacity, cycle count, condition
- **Power Consumption**: Current draw, power usage
- **Time Estimates**: Time to empty, time to full
- **Thresholds**: Low, critical, reserve battery levels
- **Alerts**: Threshold violation notifications
- **Profiles**: Power-saving, balanced, performance modes
- **History**: Bounded history of readings
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/battery-manager.json`

## CLI

```
sigmaos-battery-manager list-batteries
sigmaos-battery-manager get-battery <id>
sigmaos-battery-manager status <id>
sigmaos-battery-manager history <id>
sigmaos-battery-manager set-threshold <type> <level>
sigmaos-battery-manager profile <profile>
sigmaos-battery-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-battery-manager)

- [SigmaOS-power-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-power-manager)
- [SigmaOS-upower](https://github.com/AaryanSinghChauhan09/SigmaOS-upower)
- [SigmaOS-acpid](https://github.com/AaryanSinghChauhan09/SigmaOS-acpid)
