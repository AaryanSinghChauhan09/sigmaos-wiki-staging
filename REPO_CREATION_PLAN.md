# Repository Creation Plan

> **Snapshot (2026-11-25):** kept for history — the quota blocker was
> resolved and all planned repos have since been created/published.

## Status

- **Total SigmaOS wiki component dirs**: 271 (2026-11-25 snapshot)
- **Local implemented repos**: 117 under `~/sigmaos-repos/`
- **Wiki dirs without a GitHub repo**: 0
- **Notes**: `SigmaOS-write/view/dots/archs/calc/chee/con/cut/pager/
  screenshot/survey/video/windows-vm/console/mac-vm` pages were added for
  renamed current repos. Older `SigmaOS-oma*`/`trial`/`state-*` entries are
  legacy names superseded by those current repos, not new creation targets.
  See `SUPERSEDED.md` for the legacy → current name mapping.
- `SigmaOS-system-profile` was created and pushed on 2026-11-25; it is no
  longer pending.

All pending repositories have been created; no rate-limit wait is required.

## Pending repos — COMPLETE (0 remaining)

All previously pending repositories have been created on GitHub under
`AaryanSinghChauhan09` and verified. As of the latest sync, every name in
the former pending list exists remotely, and all component repos carry the
standard skeleton (AGENTS.md, COMPONENT.toml, README.md, LICENSE
GPL-3.0-or-later, tools-sigmaos.sh, CI workflow).

The 10 repos that existed on GitHub but were missing locally
(`SigmaOS-apache-spark`, `SigmaOS-desktop-environment`, `SigmaOS-gedit`,
`SigmaOS-gimp`, `SigmaOS-go`, `SigmaOS-kate`, `SigmaOS-obs-studio`,
`SigmaOS-onlyoffice`, `SigmaOS-podman`, `SigmaOS-redis`) have been cloned
into `sigmaos-work/` and fully standardized.

## Retry procedure

```sh
# From any shell with gh authenticated:
while read r; do
  gh repo create "AaryanSinghChauhan09/$r" --public && sleep 30
done < missing.txt
```

Create `missing.txt` by diffing wiki component dirs vs `gh repo list`.

## Notes

- All repos are public per project policy.
- Each repo gets: README, LICENSE (GPL-3.0), COMPONENT.toml, AGENTS.md,
  tools-sigmaos.sh v2, and a wiki page in sigmaos-wiki-staging.
- `SigmaOS-shell` was created and merged with pre-existing Rust
  bindings (sigmaquickshell) + new QML layer.
