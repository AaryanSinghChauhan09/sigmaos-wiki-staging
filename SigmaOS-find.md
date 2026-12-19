# SigmaOS-find

SigmaOS Find — local, on-device semantic file search (photos, PDFs, documents,
audio, video, code). Press `SUPER + CTRL + G` and describe what you are looking
for; nothing leaves the machine.

## Features

- On-device embedding search across media, documents and code
- Hyprland `SUPER + CTRL + G` binding via `hypr.sigmaos_find`
- `sigmaos-find` CLI, `sigmaos-findd` daemon, `sigmaos-find-app` GUI
- Per-user systemd unit, PKGBUILD packaging, `install.sh` setup

## Build & Test

```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
```

GUI/engine crates additionally need fontconfig, libclang and the pinned
llama.cpp engine (`scripts/fetch-engine.sh` or `SIGMAOS_FIND_LLAMA_DIR`).

## License

GPL-3.0-or-later (see repository `LICENSE`; upstream `omafind` is MIT).

## See Also

- [Registry entry](Component-SigmaOS-find.md)
- [Sub-wiki home](SigmaOS-find/Home)
- [SigmaOS Home](Home)
