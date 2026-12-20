# SigmaOS-mail-manager

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component mail-manager — Email client configuration

## Usage
```bash
sigmaos-mail-manager add-account <email> <name> <imap-server> <imap-port> <imap-sec> <smtp-server> <smtp-port> <smtp-sec>
sigmaos-mail-manager remove-account <email>
sigmaos-mail-manager list-accounts
sigmaos-mail-manager set-default <email>
sigmaos-mail-manager add-filter <id> <account> <name> <condition> <action>
sigmaos-mail-manager remove-filter <id>
sigmaos-mail-manager list-filters
sigmaos-mail-manager path
```

## Build & Test
```sh
cargo build
cargo test
```

## See Also
- [SigmaOS Home](../Home)
- [Registry entry](../Component-SigmaOS-mail-manager)
- [Full component guide](../SigmaOS-mail-manager)

