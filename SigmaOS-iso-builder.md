# SigmaOS-iso-builder

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component iso-builder — SigmaOS sigmaos-iso-builder component

## Usage
```bash
latest=https://nightly.omarchy.org/edge/latest.json    # or .../stable/latest.json
image=$(curl -fsSL "$latest" | jq -r .vm.url)
curl -fLO "$image"
curl -fsSLO "$image.sha256"
sha256sum -c "${image##*/}.sha256"
cp /usr/share/edk2/x64/OVMF_VARS.4m.fd vars.fd
qemu-system-x86_64 -enable-kvm -cpu host -smp 4 -m 4G \
  -drive if=pflash,format=raw,readonly=on,file=/usr/share/edk2/x64/OVMF_CODE.4m.fd \
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-iso-builder](https://github.com/AaryanSinghChauhan09/SigmaOS-iso-builder)

## See Also

- [Registry entry](Component-SigmaOS-iso-builder.md)
- [Sub-wiki home](SigmaOS-iso-builder/Home)
- [SigmaOS Home](Home)
