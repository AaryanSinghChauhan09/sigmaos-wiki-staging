# SigmaOS-pkgs-deb

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component pkgs-deb — SigmaOS Debian binary overlay repository tooling: reprepro trixie-sigmaos suite layout, signed .deb publish pipeline, and dpkg-deb validation

## Usage
```bash
# Validate and preview (no reprepro needed):
scripts/publish-deb.sh --dry-run path/to/package.deb
# Real publish (requires sigmaos-reprepro or reprepro on PATH;
# signing key must already be in the local keyring):
SIGMAOS_DEB_SIGN_KEY=<keyid> scripts/publish-deb.sh path/to/package.deb
# Publish a security update to the trixie-sigmaos-security suite:
scripts/publish-deb.sh --suite=trixie-sigmaos-security path/to/package.deb
```

## Build & Test
```sh
bash -n tools-sigmaos.sh
./tools-sigmaos.sh --help
```

## See Also
- [Registry entry](Component-SigmaOS-pkgs-deb)
- [SigmaOS-dget](https://github.com/AaryanSinghChauhan09/SigmaOS-dget)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-pkgs-deb](https://github.com/AaryanSinghChauhan09/SigmaOS-pkgs-deb)
