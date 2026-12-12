# SigmaOS APT

## Current status

The Rust component provides APT package operations, local `.deb` inspection through `SigmaOS-dpkg`, and read-only source discovery for classic `.list` and deb822 `.sources` files. Disabled deb822 stanzas are omitted, field names are case-insensitive, and invalid `Enabled` values fail validation.

Maturity is Alpha. CI passes 24 library tests and one integration test, formatting, clippy, build, and fleet dependency verification. No privileged package mutation or live Debian stable host test was performed.

## Connections

- Direct dependency: [SigmaOS-dpkg](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg).
- Fleet registry: [SigmaOS](https://github.com/AaryanSinghChauhan09/SigmaOS).
- The dedicated component Wiki is unavailable. The repository-hosted page documents API boundaries, agent rules, roadmap, and current gaps: [GITHUB-WIKI.md](https://github.com/AaryanSinghChauhan09/SigmaOS-apt/blob/main/GITHUB-WIKI.md).
