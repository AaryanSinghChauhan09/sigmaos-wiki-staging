# SigmaOS-ar

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Manages recording profiles (source, format, sample rate, channels, bit depth, duration limit) and recording sessions (start/stop, level metering, file output). Capture itself is delegated to a `CaptureBackend` — the real CLI wires pipewire/pulseaudio tools; tests use a deterministic fake. Level metering is computed from PCM samples so VU-meter logic is genuinely testable.

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-ar](https://github.com/AaryanSinghChauhan09/SigmaOS-ar)

## See Also

- [Registry entry](Component-SigmaOS-ar.md)
- [Sub-wiki home](SigmaOS-ar/Home)
- [SigmaOS Home](Home)
