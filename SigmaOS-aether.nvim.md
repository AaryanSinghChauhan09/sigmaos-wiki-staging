# SigmaOS-aether.nvim

SigmaOS aether.nvim component - Neovim plugin manager for SigmaOS.

## Features

- GitHub, Git, and Local plugin sources
- Start, Lazy, Filetype, and Cmd loading strategies
- Theme management
- Install event logging
- JSON persistence at `$XDG_STATE_HOME/sigmaos/aether.nvim.json`

## Build & Test

```sh
cargo build
cargo test
```

## License

GPL-3.0-or-later

## Persistence

- JSON persistence with atomic writes (temp file + rename) and owner-only `0600` permissions

## See Also

- [Sub-wiki home](SigmaOS-aether.nvim/Home)
- [SigmaOS Home](Home)
