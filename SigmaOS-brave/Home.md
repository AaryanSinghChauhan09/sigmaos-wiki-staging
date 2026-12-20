# SigmaOS-brave

Brave browser integration and launcher profile manager in Rust for SigmaOS.

## Overview

`SigmaOS-brave` manages Brave browser profiles, privacy/Shields policies, and launch arguments cleanly from Rust.

## Links

- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-brave)
- [SigmaOS project](https://github.com/AaryanSinghChauhan09/Sigma)
# SigmaOS-brave

**Category:** browser
**License:** GPL-3.0-or-later

Brave browser integration and launcher profile manager. Manages named profiles (directory, incognito default, Tor), builds launch arguments, and renders Chromium-style policy JSON (Shields level, DoH mode, telemetry/rewards toggles).

## CLI — `sigmaos-brave`

Profiles persist as JSON under `$XDG_CONFIG_HOME/sigmaos/brave-launcher.json`.

```bash
sigmaos-brave status                          # binary detection + profile count
sigmaos-brave profiles                        # list managed profiles
sigmaos-brave add Work --directory "Profile 1" --incognito --tor --flag --disable-gpu
sigmaos-brave args Work https://sigmaos.org   # print launch arguments
sigmaos-brave policy Work                     # print policy JSON
sigmaos-brave launch Work https://sigmaos.org # exec brave/brave-browser/brave-beta
```

Binary detection scans PATH for `brave`, `brave-browser`, `brave-beta`.

## Library

`BraveLauncher` validates profile names, flag format (`--` prefix), and duplicate profiles; `BravePolicy` defaults to aggressive Shields, automatic DoH, HTTPS-only, telemetry and rewards disabled.

## Tests

`cargo test` — AAA tests for launch args, duplicate rejection, and policy rendering.

## See Also
- [SigmaOS-browser](../SigmaOS-browser) — generic browser launcher
- [SigmaOS-chromium](../SigmaOS-chromium) — Chromium component
- [Registry entry](../Component-SigmaOS-brave)
- [Full component guide](../SigmaOS-brave)
- [SigmaOS Home](../Home)

