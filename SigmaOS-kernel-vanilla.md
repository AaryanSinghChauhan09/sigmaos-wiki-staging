# SigmaOS-kernel-vanilla

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component kernel-vanilla — SigmaOS kernel meta‑component for SigmaOS. Installs linux from the SigmaOS repository and applies the default SigmaOS boot‑parameters.

## Usage
```bash
make defconfig
./scripts/config --file config --enable CONFIG_VIRTIO
make -j$(nproc)
make modules_install install
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-kernel-vanilla](https://github.com/AaryanSinghChauhan09/SigmaOS-kernel-vanilla)

## See Also

- [Registry entry](Component-SigmaOS-kernel-vanilla.md)
- [Sub-wiki home](SigmaOS-kernel-vanilla/Home)
- [SigmaOS Home](Home)
