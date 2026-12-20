# SigmaOS-dpkg-shlibs

SigmaOS-dpkg-shlibs provides a reusable Rust library and CLI for ELF format
inspection, shared-library search paths, symbol-file parsing, export
comparison, and C++ name demangling.

## Usage

```sh
tools-sigmaos.sh elf-format /usr/bin/env
tools-sigmaos.sh is-elf /usr/bin/env
tools-sigmaos.sh demangle _Z3foov
tools-sigmaos.sh library-paths
```

The library is split into `elf`, `objdump`, `paths`, `symbol`, `symbolfile`,
and `cppfilt` modules. It depends on SigmaOS-dpkg-architecture for shared
architecture data and SigmaOS-dpkg for package metadata.

## Development

The repository forbids unsafe Rust and uses GPL-3.0-or-later. Its CI runs
formatting, build checks, Clippy, and integration tests. Current coverage
checks ELF header decoding, command-line reporting, and symbol-file parsing.

See the [source repository](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-shlibs),
[component registry](https://github.com/AaryanSinghChauhan09/SigmaOS-meta/blob/main/COMPONENTS.toml),
and the [SigmaOS architecture component](https://github.com/AaryanSinghChauhan09/SigmaOS-dpkg-architecture).

## See Also
- [Registry entry](../Component-SigmaOS-dpkg-shlibs)
- [Full component guide](../SigmaOS-dpkg-shlibs)
- [SigmaOS Home](../Home)
