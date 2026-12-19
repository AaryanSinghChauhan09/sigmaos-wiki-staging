# SigmaOS-langchain

SigmaOS langchain component - LangChain framework for LLM application development.

## Features

- LLM integration (OpenAI, Anthropic, Local, Custom)
- Memory management (Buffer, Summary, Vector)
- Chain orchestration
- Message tracking
- JSON persistence at `$XDG_STATE_HOME/sigmaos/langchain.json`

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

- [Registry entry](Component-SigmaOS-langchain.md)
- [Sub-wiki home](SigmaOS-langchain/Home)
- [SigmaOS Home](Home)
