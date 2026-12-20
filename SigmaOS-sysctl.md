# SigmaOS-sysctl

Kernel parameter management for SigmaOS.

## Features

- **Parameters**: Read/write kernel sysctl parameters by key
- **Categories**: Network, filesystem, memory, security, kernel, vm
- **Validation**: Type checking (int, string, bool)
- **Persistence**: Save configuration for boot
- **Groups**: List parameters by category
- **Search**: Find parameters by pattern
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/sysctl.json`

## CLI

```
sigmaos-sysctl get <key>
sigmaos-sysctl set <key> <value>
sigmaos-sysctl list [category]
sigmaos-sysctl search <pattern>
sigmaos-sysctl save
sigmaos-sysctl categories
sigmaos-sysctl path
```

## See Also
- [Registry entry](Component-SigmaOS-sysctl)

- [SigmaOS-kernel-config](https://github.com/AaryanSinghChauhan09/SigmaOS-kernel-config)
- [SigmaOS-procfs](https://github.com/AaryanSinghChauhan09/SigmaOS-procfs)
- [SigmaOS-sysfs](https://github.com/AaryanSinghChauhan09/SigmaOS-sysfs)
