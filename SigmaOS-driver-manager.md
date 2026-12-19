# SigmaOS-driver-manager

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component driver-manager — GPU driver detection and management — lists hardware, kernel driver in use, and recommended Arch packages; installs via pacman. Inspired by ubuntu-drivers / Pop!_OS driver manager.

## Usage
```bash
sigmaos-driver-manager list          # GPUs, kernel driver, recommendation
sigmaos-driver-manager recommended   # recommended package names only
sigmaos-driver-manager status        # modules + installed driver packages
sigmaos-driver-manager install PKG…  # install via pacman (sudo)
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-driver-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-driver-manager)

## See Also

- [Registry entry](Component-SigmaOS-driver-manager.md)
- [Sub-wiki home](SigmaOS-driver-manager/Home)
- [SigmaOS Home](Home)
