# SigmaOS-wiki-integration

SigmaOS wiki-integration component - Wiki integration layer.

## Features

- Wiki API
- Content sync
- Authentication
- Version control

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

- [Registry entry](Component-SigmaOS-wiki-integration.md)
- [Sub-wiki home](SigmaOS-wiki-integration/Home)
- [SigmaOS Home](Home)
