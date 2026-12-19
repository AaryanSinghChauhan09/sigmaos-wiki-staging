# SigmaOS-sound

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component sound — PipeWire/PulseAudio volume and device control — sinks, sources, mute, per-device levels (pavucontrol/KDE-volume-style CLI; wpctl preferred, pactl fallback).

## Usage
```bash
sigmaos-sound                  # sinks + sources with volume bars
sigmaos-sound volume get       # default sink volume %
sigmaos-sound volume set 75    # set default sink to 75%
sigmaos-sound mute             # toggle mute
sigmaos-sound mute get         # query mute state
sigmaos-sound sink 54          # switch default output by id or name
sigmaos-sound source "Mic"     # switch default input by name substring
sigmaos-sound outputs          # list sinks only
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-sound](https://github.com/AaryanSinghChauhan09/SigmaOS-sound)

## See Also

- [Registry entry](Component-SigmaOS-sound.md)
- [Sub-wiki home](SigmaOS-sound/Home)
- [SigmaOS Home](Home)
