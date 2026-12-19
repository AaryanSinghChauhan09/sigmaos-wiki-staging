# SigmaOS-audio-tuner

SigmaOS audio-tuner component - audio equalizer with 3-band EQ control.

## Features

- 3-band equalizer (bass, mid, treble)
- Global volume control
- Mute toggle
- Preset descriptions for common audio profiles
- JSON persistence at `$XDG_STATE_HOME/sigmaos/audio-tuner.json`

## Build & Test

```sh
cargo build
cargo test
```

## CLI Usage

```sh
sigmaos-audio-tuner add <name> <bass> <mid> <treble> <volume>
sigmaos-audio-tuner remove <name>
sigmaos-audio-tuner list
sigmaos-audio-tuner select <name>
sigmaos-audio-tuner bass <value>
sigmaos-audio-tuner mid <value>
sigmaos-audio-tuner treble <value>
sigmaos-audio-tuner volume <value>
sigmaos-audio-tuner mute
sigmaos-audio-tuner unmute
```

## License

GPL-3.0-or-later

## Persistence

- JSON persistence with atomic writes (temp file + rename) and owner-only `0600` permissions

## See Also

- [Registry entry](Component-SigmaOS-audio-tuner.md)
- [Sub-wiki home](SigmaOS-audio-tuner/Home)
- [SigmaOS Home](Home)
