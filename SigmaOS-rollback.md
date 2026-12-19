# SigmaOS-rollback

SigmaOS rollback component - transactional OS-state journal with rollback planning.

## Features

- Transaction recording with step tracking
- Rollback-last operation
- Rollback-to-generation for specific transaction states
- Inverse step planning for undo operations
- Bounded journal capacity with eviction
- JSON persistence at `$XDG_STATE_HOME/sigmaos/rollback.json`

## Build & Test

```sh
cargo build
cargo test
cargo clippy -- -D warnings
cargo fmt --check
```

## CLI Usage

```sh
sigmaos-rollback record <id> <target1> [target2...]
sigmaos-rollback rollback-last
sigmaos-rollback rollback-to <target_id>
sigmaos-rollback list
sigmaos-rollback history
sigmaos-rollback clear
```

## License

GPL-3.0-or-later

## See Also

- [Registry entry](Component-SigmaOS-rollback.md)
- [Sub-wiki home](SigmaOS-rollback/Home)
- [SigmaOS Home](Home)
