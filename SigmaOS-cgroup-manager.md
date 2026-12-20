# SigmaOS-cgroup-manager

Control group (cgroup) management for SigmaOS.

## Features

- **Cgroup Controllers**: CPU, memory, I/O, pids, devices, rdma
- **Hierarchies**: v1 and v2 cgroup hierarchy support
- **Resource Limits**: Set limits on CPU, memory, I/O, pids
- **Processes**: Add/remove processes to cgroups
- **Cgroup Creation**: Create/delete cgroups
- **Statistics**: Current usage, limits, throttling events
- **Cgroup Hierarchy**: View parent/child relationships
- **Templates**: Predefined cgroup configurations
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/cgroup-manager.json`

## CLI

```
sigmaos-cgroup-manager create <path>
sigmaos-cgroup-manager remove <path>
sigmaos-cgroup-manager list [path]
sigmaos-cgroup-manager get <path>
sigmaos-cgroup-manager set-limit <path> <controller> <value>
sigmaos-cgroup-manager add-process <path> <pid>
sigmaos-cgroup-manager remove-process <path> <pid>
sigmaos-cgroup-manager stats <path>
sigmaos-cgroup-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-cgroup-manager)

- [SigmaOS-systemd](https://github.com/AaryanSinghChauhan09/SigmaOS-systemd)
- [SigmaOS-process-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-process-manager)
- [SigmaOS-kernel-cgroups](https://github.com/AaryanSinghChauhan09/SigmaOS-kernel-cgroups)
