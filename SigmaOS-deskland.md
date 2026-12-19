# SigmaOS-deskland

SigmaOS deskland component - web-browser desktop/window manager with comprehensive workspace management.

## Features

- WindowState (Normal, Minimized, Maximized)
- WindowRect with dimension validation
- Window registry and focus/z-order behavior
- Desktop themes (SovereignDark, CatppuccinMocha, MintEmerald, ArchCyan)
- Application launcher
- Desktop surface and HTML rendering
- Start-menu state

## Build & Test

```sh
cargo build
cargo test
```

## CLI Usage

```sh
sigmaos-deskland create <title> <x> <y> <width> <height>
sigmaos-deskland focus <id>
sigmaos-deskland close <id>
sigmaos-deskland minimize <id>
sigmaos-deskland maximize <id>
sigmaos-deskland restore <id>
sigmaos-deskland snap-left <id>
sigmaos-deskland snap-right <id>
sigmaos-deskland list
sigmaos-deskland launch <app>
```

## License

GPL-3.0-or-later

## See Also

- [Registry entry](Component-SigmaOS-deskland.md)
- [Sub-wiki home](SigmaOS-deskland/Home)
- [SigmaOS Home](Home)
