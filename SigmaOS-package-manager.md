# SigmaOS package manager

## Purpose

Rust package backend API and transaction engine with explicit APT and pacman adapters. Backend selection is explicit; missing tools and invalid selectors fail closed. Commands use argument vectors and do not invoke a shell.

## Current status

- Maturity: Alpha.
- CLI: `list`, `install`, `remove`, and versioned `upgrade`.
- APT installed-state query uses `dpkg-query` and counts only fully installed packages.
- APT and pacman command adapters have deterministic injected-runner coverage.
- Host package mutations were not run during verification.
- Next milestone: route the older high-level query and command facade through the shared backend API.

## Connections

- `SigmaOS-apt-get`
- `SigmaOS-dpkg` (provides the `dpkg-query` tool)
- `SigmaOS-pacman`

## Verification

`cargo fmt --all -- --check`, `cargo test --offline`, `cargo clippy --offline --all-targets --all-features -- -D warnings`, `cargo build --offline`, CLI help, shell syntax, and component dependency checks passed.

Repository: https://github.com/AaryanSinghChauhan09/SigmaOS-package-manager
