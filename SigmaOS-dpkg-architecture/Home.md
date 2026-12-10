# SigmaOS-dpkg-architecture

SigmaOS-dpkg-architecture provides a Rust library and command-line tool for
resolving build, host, and target architectures, GNU tuples, multiarch paths,
ABI attributes, and architecture filters.

## Usage

```sh
tools-sigmaos.sh -a arm64 -q DEB_HOST_MULTIARCH
tools-sigmaos.sh -t aarch64-linux-gnu -q DEB_HOST_ARCH
tools-sigmaos.sh -L
```

Architecture tables load from `DPKG_DATADIR` when set and otherwise use the
system data directory. Sibling components can use the same table-backed
library functions to avoid duplicated architecture logic.

## Development

The repository forbids unsafe Rust and uses GPL-3.0-or-later. CI checks
formatting, build, tests, and Clippy. Six integration tests cover variable
output, GNU triplet and multiarch mappings, host tuple resolution, and positive
and negative architecture filters.

See the [source repository](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-architecture),
[component registry](https://github.com/AaryanSinghChauhan09/SigmaOS-meta/blob/main/COMPONENTS.toml),
and [SigmaOS-dpkg-shlibs](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-shlibs),
which consumes its shared architecture helpers.
