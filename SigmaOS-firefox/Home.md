# SigmaOS-firefox

Firefox profile and extension manager in Rust for SigmaOS.

## Overview

`SigmaOS-firefox` manages Firefox profiles, extensions, `profiles.ini`, and `user.js` preferences.

## Links

- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-firefox)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)

## Commands

```sh
usage: sigmaos-firefox <command> [args]
commands:
  list                              list profiles
  add <name> <path> [default]       add a profile
  pref <profile> <key> <value>      set a preference (true/false/int/string)
  prefs <profile>                   render user.js for a profile
  ini                               render profiles.ini
  args <profile> [--no-remote]      build launch arguments
```

## See Also
- [Registry entry](../Component-SigmaOS-firefox)
- [Full component guide](../SigmaOS-firefox)
- [SigmaOS Home](../Home)
