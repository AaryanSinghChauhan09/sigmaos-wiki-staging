# SigmaOS-mkinitcpio

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component mkinitcpio — SigmaOS SigmaOS-arch-mkinitcpio component

## Usage
```bash
sigmaos-mkinitcpio add-hook <id> <name> <type> <script>
sigmaos-mkinitcpio remove-hook <id>
sigmaos-mkinitcpio list-hooks
sigmaos-mkinitcpio add-preset <id> <name> <kernel> <hooks> <compression> <output> <config>
sigmaos-mkinitcpio remove-preset <id>
sigmaos-mkinitcpio list-presets
sigmaos-mkinitcpio default-hooks
sigmaos-mkinitcpio path
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-mkinitcpio)
- [Full component guide](../SigmaOS-mkinitcpio)

