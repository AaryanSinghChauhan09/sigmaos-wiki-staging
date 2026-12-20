# SigmaOS-container-runtime

Container runtime management for SigmaOS.

> **Implementation status:** the crate currently provides the runtime
> *core* — `ContainerConfig` validation, namespace/cgroup resource
> specs, mount/env checks, an OCI-aligned image unpack planner
> (`UnpackPlan`), and a lifecycle state machine
> (created → running ⇄ paused → stopped → removed) with enforced
> transitions. Image pulling, the container CLI, and the low-level
> namespace/cgroup executor are planned follow-ups; see
> `Future-Plan.md`.

## Features

- **Container Images**: Pull, list, remove container images
- **Containers**: Create, start, stop, remove containers
- **Networking**: Container network configuration
- **Storage**: Volume management and storage drivers
- **Resource Limits**: CPU, memory, disk limits per container
- **Security**: Seccomp profiles, AppArmor, capabilities
- **Container Registries**: Configure registry sources
- **Image Layers**: View and manage image layers
- **Container Status**: Running, stopped, paused, exited
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/container-runtime.json`

## CLI

```
sigmaos-container-runtime pull <image>
sigmaos-container-runtime images
sigmaos-container-runtime create <id> <image>
sigmaos-container-runtime start <id>
sigmaos-container-runtime stop <id>
sigmaos-container-runtime remove <id>
sigmaos-container-runtime list-containers
sigmaos-container-runtime get-container <id>
sigmaos-container-runtime set-limit <id> <resource> <value>
sigmaos-container-runtime path
```

## See Also
- [Registry entry](Component-SigmaOS-container-runtime)

- [SigmaOS-podman](https://github.com/AaryanSinghChauhan09/SigmaOS-podman)
- [SigmaOS-docker](https://github.com/AaryanSinghChauhan09/SigmaOS-docker)
- [SigmaOS-containerd](https://github.com/AaryanSinghChauhan09/SigmaOS-containerd)
