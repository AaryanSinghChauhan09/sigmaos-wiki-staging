# SigmaOS APT

## Current status

The Rust component provides APT package operations, local `.deb` inspection through `SigmaOS-dpkg`, and read-only source discovery for classic `.list` and deb822 `.sources` files. Disabled deb822 stanzas are omitted, field names are case-insensitive, and invalid `Enabled` values fail validation.

Maturity is Alpha. CI passes 25 library tests and 1 integration test on Ubuntu and Debian stable. Debian stable CI queries the installed `bash` package and parses the image’s configured APT sources without installing or removing packages.

## Connections

- Direct dependency: [SigmaOS-dpkg](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg).
- Fleet registry: [SigmaOS](https://github.com/AaryanSinghChauhan09/SigmaOS).
- The dedicated component Wiki is unavailable. See the maintained [repository Wiki fallback](https://github.com/AaryanSinghChauhan09/SigmaOS-apt/blob/main/GITHUB-WIKI.md) for API boundaries, agent rules, and remaining gaps.

## See Also

- [Registry entry](Component-SigmaOS-apt.md)
- [Sub-wiki home](SigmaOS-apt/Home)
- [SigmaOS Home](Home)
