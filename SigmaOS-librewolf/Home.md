# SigmaOS-librewolf

LibreWolf hardened Firefox profile manager in Rust for SigmaOS.

## Overview

`SigmaOS-librewolf` manages hardened LibreWolf profiles, generates `librewolf.overrides.cfg`, and audits privacy settings.

## Links

- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-librewolf)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)

## Commands

```sh
usage: sigmaos-librewolf <command> [args]
commands:
  list                              list profiles
  add <name> <level>                add profile (standard|strict|paranoid)
  override <name> <key> <value>     set a custom override
  render <name>                     render librewolf.overrides.cfg
  audit <name>                      audit warnings for a profile
```

## See Also

- [Registry entry](../Component-SigmaOS-librewolf.md)
- [SigmaOS Home](../Home)
