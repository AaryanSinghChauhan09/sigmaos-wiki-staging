# SigmaOS-udevd

Device event daemon and udev management for SigmaOS.

## Features

- **Device Rules**: Add/remove udev rules with matching criteria
- **Device Events**: Track device add/remove/change events
- **Rule Conditions**: Match by subsystem, kernel name, attributes
- **Actions**: Set permissions, ownership, run scripts, symlink
- **Event Log**: Bounded history of device events
- **Priority**: Rule evaluation order
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/udevd.json`

## CLI

```
sigmaos-udevd add-rule <id> <subsystem> <action>
sigmaos-udevd remove-rule <id>
sigmaos-udevd list-rules
sigmaos-udevd get-rule <id>
sigmaos-udevd list-events
sigmaos-udevd events-by-device <device>
sigmaos-udevd path
```

## See Also
- [Registry entry](Component-SigmaOS-udevd)

- [SigmaOS-device-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-device-manager)
- [SigmaOS-hardware-detection](https://github.com/AaryanSinghChauhan09/SigmaOS-hardware-detection)
- [SigmaOS-hotplug](https://github.com/AaryanSinghChauhan09/SigmaOS-hotplug)
