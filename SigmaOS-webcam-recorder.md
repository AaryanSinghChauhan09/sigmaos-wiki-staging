# SigmaOS-webcam-recorder

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS webcam recorder — Webcam photo / video recorder. SigmaOS component: **webcam-recorder**.

## Architecture
- **Language / Runtime:** `rust` (Tier: `standard`, Stability: `beta`)
- **Docs:** see `COMPONENT.toml` and `README.md` in the component repository.

## CLI Reference
- **Binary:** `sigmaos-webcam-recorder`

## Commands

```sh
usage: sigmaos-webcam-recorder <command> [args]
commands:
  attach <device-node> <name>       attach a camera (e.g. /dev/video0 'USB Cam')
  format <min-fps>                  select best format at >= fps
  start                              begin recording
  pause                              pause recording
  resume                             resume recording
  stop                               stop recording
  segment <secs>                     set segment rotation seconds
  status                             recorder state + elapsed
```

## Links
- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-webcam-recorder)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)
