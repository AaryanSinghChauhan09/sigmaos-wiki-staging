# SigmaOS-vpn-pia

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
VPN profile manager for SigmaOS. WireGuard/OpenVPN/IPsec/OpenConnect profiles with autoconnect. Rust crate with a pure, testable library
(`#![forbid(unsafe_code)]`) plus a JSON-persisted CLI.

## Commands

- `sigmaos-vpn add/remove/list/get/autoconnect/auto/by-kind/path`
- State persists under `$XDG_STATE_HOME/sigmaos/`.

## See Also

- [Registry entry](../Component-SigmaOS-vpn-pia.md)
- [SigmaOS Home](../Home)
