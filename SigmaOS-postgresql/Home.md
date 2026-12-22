# SigmaOS-postgresql

PostgreSQL connection config manager and DSN builder in Rust for SigmaOS.

## Overview

PostgreSQL connection configuration manager and password-free DSN builder

## Links

- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-postgresql)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)

## Commands

```sh
usage: sigmaos-postgresql <command> [args]
commands:
  set host <h> port <p> db <d> user <u>   configure connection
  ssl <disable|prefer|require|verify-full> set SSL mode
  timeout <secs>                      set connect timeout
  show                                 show current config
  dsn                                  print libpq DSN (password from PGPASSWORD)
  jdbc                                 print JDBC URL
  status                               config path + summary
```

## See Also
- [Registry entry](../Component-SigmaOS-postgresql)
- [Full component guide](../SigmaOS-postgresql)
- [SigmaOS Home](../Home)
