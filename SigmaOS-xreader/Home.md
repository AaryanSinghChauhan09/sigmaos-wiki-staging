# SigmaOS-xreader

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
Document reader handler registry for SigmaOS — extension->command handlers for documents. Rust crate with a pure, testable library
(`#![forbid(unsafe_code)]`) plus a JSON-persisted CLI.

## Commands

- `sigmaos-xreader assoc/unassoc/list/get/which/open`
- `path` — print state file location
- State persists under `$XDG_STATE_HOME/sigmaos/`.

## See Also

- [Registry entry](../Component-SigmaOS-xreader.md)
- [SigmaOS Home](../Home)
