# SigmaOS-apt-cacher

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component apt-cacher — apt-cacher(8)-compatible configuration model + .deb overlay packaging

## Usage
```bash
apt-cacher --conf=/etc/apt/apt-cacher.conf check
apt-cacher get cache_dir
apt-cacher list allowed_hosts
apt-cacher acl archive.ubuntu.com
apt-cacher remap /ubuntu/dists/stable/Release
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-apt-cacher](https://github.com/AaryanSinghChauhan09/SigmaOS-apt-cacher)

## See Also

- [Registry entry](Component-SigmaOS-apt-cacher.md)
- [Sub-wiki home](SigmaOS-apt-cacher/Home)
- [SigmaOS Home](Home)
