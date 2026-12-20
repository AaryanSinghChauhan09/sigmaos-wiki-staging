# SigmaOS-sensor-manager

Hardware sensor monitoring for SigmaOS.

## Features

- **Sensor Types**: Temperature, fan, voltage, power, current, humidity
- **Sensor Registration**: Add/remove hardware sensors
- **Thresholds**: Min/max and critical thresholds per sensor
- **Alert Levels**: Normal, warning, critical
- **Readings**: Bounded history of sensor readings
- **Aggregation**: Average, min, max per sensor type
- **Violation Counting**: Track threshold violations
- **Sensor Discovery**: Auto-detect available sensors
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/sensor-manager.json`

## CLI

```
sigmaos-sensor-manager add-sensor <id> <type> <name>
sigmaos-sensor-manager remove-sensor <id>
sigmaos-sensor-manager list-sensors
sigmaos-sensor-manager get-sensor <id>
sigmaos-sensor-manager record-reading <id> <value>
sigmaos-sensor-manager set-threshold <id> <type> <value>
sigmaos-sensor-manager history <id>
sigmaos-sensor-manager by-type <type>
sigmaos-sensor-manager stats
sigmaos-sensor-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-sensor-manager)

- [SigmaOS-hwmon](https://github.com/AaryanSinghChauhan09/SigmaOS-hwmon)
- [SigmaOS-lm-sensors](https://github.com/AaryanSinghChauhan09/SigmaOS-lm-sensors)
- [SigmaOS-system-monitor](https://github.com/AaryanSinghChauhan09/SigmaOS-system-monitor)
