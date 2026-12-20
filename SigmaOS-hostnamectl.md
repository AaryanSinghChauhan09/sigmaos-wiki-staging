# SigmaOS-hostnamectl

System identity and hostname management for SigmaOS.

## Features

- **Hostname**: Set/get static and transient hostname
- **Pretty Hostname**: Human-readable hostname
- **Icon Name**: Icon for system identification
- **Chassis**: System type (desktop, laptop, server, vm, etc.)
- **Deployment**: Deployment environment (dev, staging, prod)
- **Location**: Physical location of system
- **Kernel Info**: Kernel name, version, architecture
- **OS Info**: OS name, version, ID
- **Virtualization**: Detect virtualization type
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/hostnamectl.json`

## CLI

```
sigmaos-hostnamectl set-hostname <name>
sigmaos-hostnamectl set-pretty-hostname <name>
sigmaos-hostnamectl set-icon-name <name>
sigmaos-hostnamectl set-chassis <type>
sigmaos-hostnamectl set-deployment <env>
sigmaos-hostnamectl set-location <location>
sigmaos-hostnamectl status
sigmaos-hostnamectl path
```

## See Also
- [Registry entry](Component-SigmaOS-hostnamectl)

- [SigmaOS-hostname](https://github.com/AaryanSinghChauhan09/SigmaOS-hostname)
- [SigmaOS-systemd-hostnamed](https://github.com/AaryanSinghChauhan09/SigmaOS-systemd-hostnamed)
- [SigmaOS-identity](https://github.com/AaryanSinghChauhan09/SigmaOS-identity)
