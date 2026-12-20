# SigmaOS-jails

**Category:** Security

Lightweight process, filesystem, and capability isolation for SigmaOS—providing least-privilege rootfs jails, network isolation modes, and resource ceilings.

Part of [SigmaOS](https://github.com/AaryanSinghChauhan09/Sigma).

## See Also
- [Registry entry](Component-SigmaOS-jails)
- [SigmaOS Home](Home)
- [SigmaOS-recovery-system](SigmaOS-recovery-system)
- [SigmaOS-rollback](SigmaOS-rollback)
- [SigmaOS-zfs-integration](SigmaOS-zfs-integration)

## CLI — `sigmaos-jails`

Wraps `systemd-nspawn`, `chroot`, or `unshare` (first found on PATH).

```bash
sigmaos-jails list                  # machinectl list / /var/lib/jails / scopes
sigmaos-jails status                # isolation tool detection
sigmaos-jails create <name> <rootfs>
sigmaos-jails enter <name>          # machinectl login or chroot bash
sigmaos-jails stop <name>
```

The `sigmaos_jails` library also provides a pure in-memory jail registry (`JailError`, lifecycle states) for embedded use.
