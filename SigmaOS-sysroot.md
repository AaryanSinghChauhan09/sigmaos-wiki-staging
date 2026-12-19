# SigmaOS-sysroot

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Assembles the directory tree that becomes the bootable system: ```text <sysroot>/ boot/vmlinuz-<triple> kernel image boot/initramfs-<triple>.img initramfs archive usr/bin/… userland binaries (coreutils…) usr/lib/… libraries etc/… configuration ```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-sysroot](https://github.com/AaryanSinghChauhan09/SigmaOS-sysroot)

## See Also

- [Registry entry](Component-SigmaOS-sysroot.md)
- [Sub-wiki home](SigmaOS-sysroot/Home)
- [SigmaOS Home](Home)
