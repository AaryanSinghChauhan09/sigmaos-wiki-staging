# SigmaOS-kernel-rocky

SigmaOS component: **SigmaOS-kernel-rocky**.

## Description

SigmaOS kernel variant providing boot parameters and default configuration for rocky-compatible fallback stacks. Used by `SigmaOS-system-profile` fallback resolution when the primary kernel component is unhealthy.

## Fallback Chain

Registered in `system.toml` under `[fallbacks]` so a failed primary kernel can be substituted by a stable variant (debian, ubuntu, mint, rocky, rhel, suse, nixos).

## See Also
- [Registry entry](Component-SigmaOS-kernel-rocky)

- [Home](Home.md)
- [SigmaOS-kernel](SigmaOS-kernel.md)
- [SigmaOS-system-profile](SigmaOS-system-profile.md)
