# SigmaOS-wiki-client

SigmaOS arch-wiki component - Arch wiki documentation management.

## Features

- Wiki page management with category organization
- Page content storage with timestamps
- Category-based page listing
- JSON persistence at `$XDG_STATE_HOME/sigmaos/arch-wiki.json`

## Build & Test

```sh
cargo build
cargo test
cargo clippy -- -D warnings
cargo fmt --check
```

## CLI Usage

```sh
sigmaos-wiki-client add <title> <category> <content>
sigmaos-wiki-client get <title>
sigmaos-wiki-client list-category <category>
sigmaos-wiki-client save
sigmaos-wiki-client load
```

## License

GPL-3.0-or-later

## Persistence

- JSON persistence with atomic writes (temp file + rename) and owner-only `0600` permissions

## See Also

- [Registry entry](Component-SigmaOS-wiki-client.md)
- [Sub-wiki home](SigmaOS-wiki-client/Home)
- [SigmaOS Home](Home)
