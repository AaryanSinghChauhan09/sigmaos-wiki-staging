# SigmaOS-fmt

SigmaOS-fmt reflows plain-text paragraphs while preserving words, paragraph
breaks, indentation, and optional line prefixes. It is provided as a Rust
library and as the `sigmaos-fmt` command-line tool.

## Usage

```sh
sigmaos-fmt -w 72 document.txt
cat document.txt | sigmaos-fmt -u
sigmaos-fmt --prefix='> ' notes.txt
```

With no file arguments, the command reads standard input. Use `-` to read
standard input alongside files. Each file is formatted independently.

The component supports configurable maximum and preferred line widths, crown
and tagged indentation, split-only mode, uniform spacing, and prefix filtering.
Line width is measured in bytes; tabs expand to eight-column stops. Unbroken
words are preserved and can exceed the selected width.

## Development

The crate forbids unsafe Rust and uses GPL-3.0-or-later. CI checks formatting,
build, tests, Clippy, and the `tools-sigmaos.sh` interconnect. Twelve integration
tests cover paragraph behavior, spacing, crown and tagged indentation, prefixes,
long tokens, repeated formatter calls, and CLI validation. A future milestone
will evaluate optional Unicode display-column measurement while preserving the
documented byte-width contract.

See the [component repository](https://github.com/AaryanSinghChauhan09/SigmaOS-fmt)
for source and the [component registry](https://github.com/AaryanSinghChauhan09/SigmaOS-meta/blob/main/COMPONENTS.toml)
for its integration contract.

## See Also
- [Registry entry](../Component-SigmaOS-fmt)
- [Full component guide](../SigmaOS-fmt)
- [SigmaOS Home](../Home)
