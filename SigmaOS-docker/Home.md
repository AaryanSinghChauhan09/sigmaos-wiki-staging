# SigmaOS-docker

> Rootless container engine tooling

## Status

- **Component**: sigmaos-docker
- **State**: Implemented — Rust CLI over OmarchyDockerRootlessEngine
- **Source**: https://github.com/AaryanSinghChauhan09/SigmaOS-docker

## Overview

SigmaOS-native rootless container tooling inspired by Omarchy's
docker-no-group approach. Generates the configuration needed to run
Docker (or Podman) rootless: `daemon.json`, `/etc/subuid`/`subgid`
entries, a systemd user unit for `dockerd-rootless`, and rootless
`docker run` commands with user-namespace isolation.

## Commands

```sh
sigmaos-docker daemon-json [--mode rootless|podman|privileged]
sigmaos-docker subuid <user>
sigmaos-docker systemd-unit
sigmaos-docker run <name> <image>
sigmaos-docker mode [mode]
```

## Modes

- `rootless` (default) — userns-remap, no-new-privileges, slirp4netns
- `podman` — crun + netavark + keep-id
- `privileged` — traditional docker group mode

## See Also
- [SigmaOS-container-engine](../SigmaOS-container-engine) — container engine component
- [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO) — the shipping Arch-based distribution image
- [Registry entry](../Component-SigmaOS-docker)
- [Full component guide](../SigmaOS-docker)
- [SigmaOS Home](../Home)

