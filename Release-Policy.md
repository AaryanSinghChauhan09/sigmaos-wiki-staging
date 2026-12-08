# SigmaOS release policy

Working decision (see `SIGMAOS_ARCH_DERIVATIVE_GAP_PLAN.md` decision log):
Arch-based rolling base + signed SigmaOS overlay, Manjaro-style channels,
Debian-style release integrity.

## Versioning

Releases are named `SigmaOS YY.MM` (e.g. `SigmaOS 26.03`), cut quarterly.
The version is a snapshot marker, not a compatibility promise — the base
stays rolling Arch between releases.

- `stable` channel — snapshot-tested overlay packages only. ISO point
  releases ship from this channel.
- `unstable` channel — rolling overlay tracking `main`. For enthusiasts;
  no ISO is cut from it except optional nightly/edge builds.

Arch packages themselves are never pinned or held back (EndeavourOS rule:
no Manjaro-style frozen mirrors). SigmaOS divergence lives only in the
overlay repo.

## What makes a release

A `YY.MM` release is cut when:

1. The `stable` overlay branch has been snapshot-tested for at least two
   weeks without a rollback.
2. The ISO builds green from a tagged commit (`sigmaos-iso-make`).
3. Packages are signed (`repo-add --sign`) and the ISO checksum/signature
   is published.

## Support window

Each quarterly release is supported for two subsequent quarters (6 months).
Hardware enablement fixes may be backported to the oldest supported
release; everything else lands on `unstable`/`main` only.

## Rollback story

- **Before update**: `sigmaos-update` and `sigmaos-security-update`
  create a Snapper snapshot on Btrfs installs; `sigmaos-snapshot restore`
  or `snapper rollback` returns to it.
- **Bad overlay release**: the `stable` branch is reverted to the last
  green tag and `repo.sigmaos` is republished; clients on `stable` pick
  it up on next sync. `unstable` is never rolled back — fix forward.
- **Bad ISO**: previous ISO remains published; checksums page keeps all
  releases.

## Signing and integrity

- Overlay packages are GPG-signed; clients verify via the
  `sigmaos-keyring` package (`pacman-key --populate sigmaos`).
- ISOs ship with detached signatures and a published checksums file.
- Every pin in `iso.pacman.conf` / HoldPkg policy has a documented reason
  and review trigger (see `SigmaOS-iso-builder/plans/holdpkg-policy.md`).
