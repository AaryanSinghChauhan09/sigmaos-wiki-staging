# SigmaOS-dpkg-architecture

- Full component guide: [SigmaOS-dpkg-architecture](../SigmaOS-dpkg-architecture)

SigmaOS-dpkg-architecture is a faithful Rust port of `dpkg-architecture`
— resolves build, host, and target architectures, GNU tuples, multiarch
paths, ABI attributes, and architecture wildcard filters via the
`Dpkg::Arch` table engine (cputable/ostable/abitable/tupletable under
`DPKG_DATADIR`).

## Usage

```sh
dpkg-architecture -a arm64 -q DEB_HOST_MULTIARCH
dpkg-architecture -t aarch64-linux-gnu -q DEB_HOST_ARCH
dpkg-architecture -L
```

Commands: `-l`/`-L`/`-e`/`-i`/`-q`/`-s`/`-u`/`-c`. Options include
`-a`/`-t`/`-A`/`-T` arch+type overrides, `-W`/`-B`/`-E` list-known
filters, `--print-format shell|make`, and `-f`/`--force`.

## Verification

375/375 differential scenarios byte-identical vs real
dpkg-architecture 1.22.6 (stdout/stderr/rc) — commands, options, env
vars, `-c` exec semantics, custom `DPKG_DATADIR` tables, and
uninit-warning fidelity. Six integration tests; clippy/fmt clean.

## Development

The repository forbids unsafe Rust and uses GPL-3.0-or-later. Sibling
components consume its table-backed library helpers for architecture
resolution.

See the [source repository](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-architecture),
[component registry](https://github.com/AaryanSinghChauhan09/SigmaOS-meta/blob/main/COMPONENTS.toml),
and [SigmaOS-dpkg-shlibs](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-shlibs),
which consumes its shared architecture helpers.
