# SigmaOS-welcome-screen

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS welcome screen — First-run welcome screen / setup wizard. SigmaOS component: **welcome-screen**.

## Architecture
- **Language / Runtime:** `rust` (Tier: `standard`, Stability: `beta`)
- **Docs:** see `COMPONENT.toml` and `README.md` in the component repository.

## CLI Reference
- **Binary:** `sigmaos-welcome-screen`

## Commands

```sh
usage: sigmaos-welcome-screen <command> [args]
commands:
  start                    begin the wizard
  next                     advance to the next step
  skip                     skip the current step
  language <lang>          select language
  theme <name>             select theme
  user <name>              set username
  host <name>              set hostname
  status                   current step, state, selections
  reset                    reset the wizard
```

## Links
- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-welcome-screen)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)

## See Also

- [Registry entry](Component-SigmaOS-welcome-screen.md)
- [Sub-wiki home](SigmaOS-welcome-screen/Home)
- [SigmaOS Home](Home)
