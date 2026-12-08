# Hardware notes

## Firmware

SigmaOS ships `linux-firmware`, `sof-firmware`, and `alsa-firmware` on the
ISO. Sound firmware (SOF/ALSA) is installed per machine at install time —
only the blobs your audio hardware needs are added.

## NVIDIA

- Open kernel modules (`nvidia-open`) are the default path where
  supported; proprietary `nvidia`/`nvidia-utils` variants are available in
  the package set for machines that need them.
- Very new GPUs may need a newer kernel — `sigmaos-kernel list` shows
  installed kernels and `sigmaos-kernel set <name>` switches the default.

## Qualcomm Snapdragon (aarch64)

Snapdragon laptops are supported through dedicated early-startup firmware
staging and per-model audio/sensor packages. Check the device's DMI name
against the per-model package list before installing; the installer stages
Windows-supplied firmware automatically when present.

## Apple Silicon Macs

Asahi Linux support is handled by the `sigmaos-aarch64-apple` package set.
Wi-Fi and some input devices depend on Asahi firmware versions — keep the
system updated.

## Virtual machines

The ISO boots in QEMU/virt-manager with UEFI. For testing builds there is
`sigmaos-iso-test` / `sigmaos-vm` tooling in the iso-builder repository.

## Laptops: suspend, brightness, audio

Defaults target working suspend (S3 where firmware allows), brightness
keys via `brightnessctl`/`ddcutil`, and PipeWire audio with
`wireplumber`. If suspend fails on a specific model, check for a
model-specific package in `sigmaos-aarch64-*.packages` or the x86
per-model lists.
