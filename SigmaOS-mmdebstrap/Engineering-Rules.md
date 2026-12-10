# SigmaOS-mmdebstrap Engineering Rules

These rules apply to changes in the SigmaOS-mmdebstrap component.

## Code and security

- Keep `#![forbid(unsafe_code)]` enabled.
- Do not hardcode secrets; use environment variables or an approved secret manager.
- Use SigmaOS identity in shipped code and documentation.
- Keep destructive package and filesystem operations guarded by explicit validation and safe defaults.
- Preserve the `GPL-3.0-or-later` license.

## Repository and integration

- Keep `main` as the single long-lived branch. Use feature branches for work that needs tests, and merge only after the required checks pass.
- Keep `COMPONENT.toml` accurate. When changing declared `provides` or `depends_on` values, update the SigmaOS component registry as well.
- The declared integration boundaries are SigmaOS-apt and SigmaOS-dpkg. Keep dependency behavior and implementation status explicit.

## Verification

Use Arrange-Act-Assert tests for behavior changes. Keep tests fast, isolated, repeatable, self-validating, and deterministic. The documented component gates are:

```sh
cargo fmt --all -- --check
cargo clippy --all-targets --all-features -- -D warnings
cargo build
cargo test
```

Report which checks ran and distinguish unit or command-orchestration coverage from real package acquisition, installation, and boot validation.
