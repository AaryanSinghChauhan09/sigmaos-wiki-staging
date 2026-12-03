# Package Repository (repo.sigmaos)

SigmaOS ships a signed binary overlay repository — `repo.sigmaos` —
following the EndeavourOS `endeavouros`-repo model: Arch packages always
come from official Arch mirrors; SigmaOS packages come from our own repo.

## Layout

```
repo.sigmaos/
  stable/x86_64/     # snapshot-tested overlay
  unstable/x86_64/   # rolling overlay
```

Each branch directory contains `sigmaos.db.tar.gz` (+ `.sig`),
`sigmaos.files.tar.gz` (+ `.sig`), `sigmaos.db` / `sigmaos.files`
symlinks, and the `.pkg.tar.zst` packages.

## Client configuration

The `[sigmaos]` block is appended to `/etc/pacman.conf` automatically by
the `sigmaos-repo-keyring` package (or by `customize_airootfs.sh` during
ISO builds once the release key is present):

```ini
[sigmaos]
SigLevel    = Required DatabaseOptional
Server      = https://raw.githubusercontent.com/AaryanSinghChauhan09/SigmaOS-repo/main/repo.sigmaos/stable/x86_64
```

The signing key lives at `/usr/share/pacman/keyrings/sigmaos-repo.gpg`
and is imported + locally signed (`pacman-key --lsign-key`) on install.

For the rolling channel, add a second block:

```ini
[sigmaos-unstable]
SigLevel    = Required DatabaseOptional
Server      = https://raw.githubusercontent.com/AaryanSinghChauhan09/SigmaOS-repo/main/repo.sigmaos/unstable/x86_64
```

## Building and publishing

All tooling lives in the `SigmaOS-repo` repository:

```sh
# Build every pkgs/*/PKGBUILD in an archlinux container and populate
# repo.sigmaos/unstable (ephemeral CI signing key):
scripts/build-packages.sh unstable

# Rebuild the repo db for a branch from existing packages:
scripts/repo-update.sh stable /path/to/pkgdir

# Publish a branch to the mirror:
scripts/repo-publish.sh stable user@repo-host:/srv/repo/
```

Release builds inject the real signing key via `SIGMAOS_GPG_KEY_FILE`
(never commit private key material).

## Rules

- Only SigmaOS-authored packages belong here — never rebuild Arch packages.
- `stable` is bumped only after the ISO/VM smoke test passes.
- `sigmaos-base` is the meta-package documenting everything SigmaOS adds
  on top of Arch `base`.
