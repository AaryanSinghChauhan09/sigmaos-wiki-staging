# SigmaOS-trino

Trino/Presto distributed SQL query federation client in Rust for SigmaOS.

## Overview

`SigmaOS-trino` provides a Rust client abstraction for Trino/Presto query federation, including protocol header construction, catalog registry validation, and query state tracking.

## Links

- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-trino)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)

## Commands

```sh
usage: sigmaos-trino <command> [args]
commands:
  config set <coordinator-url> <user> [catalog] [schema] [source] [timeout-secs]
  config show
  catalog add <name> <connector> [key=value...]
  catalogs
  url                                  statement endpoint URL
  headers \"<sql>\" [catalog] [schema]    build protocol headers for a query
  validate <catalog.schema.table>      validate a table reference
```

## See Also
- [Registry entry](../Component-SigmaOS-trino)
- [Full component guide](../SigmaOS-trino)
- [SigmaOS Home](../Home)
