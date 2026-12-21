# SigmaOS owe

Animated desktop wallpaper player for the Hyprland session — plays
video files, GIFs, and still images as the desktop background.

> Note: despite the name, this is **not** the 802.11w OWE wireless
encryption protocol — `owe` here is the wallpaper tool (upstream name
kept). The `OWE_*` symbols in the C sources are just the project's
identifier prefix.

## What it is

- `owed` — policy daemon: watches the background symlink and Hyprland,
  lock, idle, DPMS, and battery state; commands the renderer.
- `owe-render` — C renderer owning the layer-shell surfaces while a
  moving background plays; decodes video once through `libmpv` with
  hardware decode and draws N outputs; stills draw as a static GL
  texture in battery poster mode.
- `owe` — CLI controlling every daemon and renderer function
  (`current`, `list`, `status`, `launch`, …).
- `owe-idle` — hypridle helper: pauses on idle, resumes on activity.
- `sigmaos-owe` — Rust launcher shim that resolves and execs `owe`.

Supported video containers: `mp4`, `mkv`, `webm`, `mov`, `avi`,
`mpeg`, `ts`, `wmv`, `flv`, `ogv`, `3gp`.

## Installation

```bash
sigmaos pkg add owe
systemctl --user enable --now owed.service
```

Experimental — see the repo's `docs/performance-follow-up.md` for
known issues.

## See Also
- [Registry entry](Component-SigmaOS-owe)
- [Sub-wiki home](SigmaOS-owe/Home)
- [SigmaOS-themes](SigmaOS-themes/Home) — theme integration
