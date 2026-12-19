# SigmaOS-news

SigmaOS arch-news component - Arch news feed and announcement management.

## Features

- News feed management with author tracking
- Recent news listing with configurable limit
- News item validation (title, URL required)
- JSON persistence at `$XDG_STATE_HOME/sigmaos/arch-news.json`

## Build & Test

```sh
cargo build
cargo test
cargo clippy -- -D warnings
cargo fmt --check
```

## CLI Usage

```sh
sigmaos-news add <id> <title> <url> <author> [content]
sigmaos-news remove <id>
sigmaos-news list
sigmaos-news recent [limit]
sigmaos-news save
sigmaos-news load
```

## License

GPL-3.0-or-later

## Persistence

- JSON persistence with atomic writes (temp file + rename) and owner-only `0600` permissions

## See Also

- [Registry entry](Component-SigmaOS-news.md)
- [Sub-wiki home](SigmaOS-news/Home)
- [SigmaOS Home](Home)
