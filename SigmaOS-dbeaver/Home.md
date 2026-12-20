# SigmaOS-dbeaver

DBeaver connection config reader and writer in Rust for SigmaOS.

## Overview

`SigmaOS-dbeaver` is a modular Rust component for SigmaOS.

## Links

- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-dbeaver)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)

## Commands

```sh
usage: sigmaos-dbeaver <command> [args]
commands:
  add <name> <driver> <host> <database> <user> [port] [readonly]
  remove <name>
  list
  get <name>
  by-driver <driver>             postgresql|mysql|sqlite|mongodb|redis
  dsn <name>                     JDBC-style DSN
```

## See Also
- [Registry entry](../Component-SigmaOS-dbeaver)
- [Full component guide](../SigmaOS-dbeaver)
- [SigmaOS Home](../Home)
