# SigmaOS-sql

SigmaOS sql component - SQL query interface.

## Features

- SQL execution
- Query builder
- Result formatting
- Multiple dialects

## Build & Test

```sh
cargo build
cargo test
```

## License

GPL-3.0-or-later

## Persistence

- JSON persistence at `$XDG_STATE_HOME/sigmaos/sql.json` — written atomically (temp file + rename) with owner-only `0600` permissions

## See Also

- [Registry entry](Component-SigmaOS-sql.md)
- [Sub-wiki home](SigmaOS-sql/Home)
- [SigmaOS Home](Home)
