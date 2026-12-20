# SigmaOS-makechrootpkg

Clean-chroot package builder — isolated, reproducible PKGBUILD builds.

## Purpose

Plan and validate building a package inside an isolated chroot:
chroot spec validation, ordered bind-mount plan (proc/sys/dev +
build dir + extras) with reverse-order unmount, dependency install +
makepkg command construction, and `SOURCE_DATE_EPOCH`-based
reproducible build environment.

## API

- `ChrootSpec::new(chroot, build_dir)` + `validate()`
- `mount_plan()` / `unmount_plan()` — ordered bind mounts, reverse cleanup
- `command_plan()` — pacman dep install + makepkg argv
- `build_env()` — env incl. SOURCE_DATE_EPOCH
- `plan_summary()` — deterministic dry-run output

## See Also
- [Registry entry](Component-SigmaOS-makechrootpkg)

- [SigmaOS-abs](SigmaOS-abs) — repo-level build ordering
- [SigmaOS-makepkg](SigmaOS-makepkg) — single-package build
- [SigmaOS-container-runtime](SigmaOS-container-runtime) — container isolation alternative
