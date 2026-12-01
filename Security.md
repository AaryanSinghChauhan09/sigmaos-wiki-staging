# SigmaOS Security Model

> Defense-in-depth, memory safety, least privilege, and cryptographic verification across all SigmaOS components.

## Core Security Principles

1. **Memory Safety (`#![forbid(unsafe_code)]`)**
   All userspace Rust components enforce `#![forbid(unsafe_code)]` at the crate root, eliminating undefined behavior, buffer overflows, and use-after-free vulnerabilities at compile time.

2. **Least Privilege & Sandboxing**
   - **`SigmaOS-app-env`**: Defines isolated application runtime profiles with explicit filesystem mount modes (`ro`/`rw`), environment allowlists, and opt-in network access.
   - **`SigmaOS-local-ai`**: Runs local model containers rootless with read-only root filesystems, dropped Linux capabilities, internal-only networks, and authenticated loopback endpoints.
   - **AppArmor & Mandatory Access Control**: System services and user applications are confined to minimal required capabilities via **`SigmaOS-security-hardening`**.

3. **Cryptographic Verification & Signing**
   - **`SigmaOS-signed`**: Artifact and package signature verification before installation or execution.
   - **`SigmaOS-openpgpkey`**: OpenPGP key management and trust verification for system packages and repositories.

4. **Continuous Security Auditing**
   - **`SigmaOS-sec-audit`**: Automated security auditing for configuration drift, unsafe permissions, exposed secrets, and policy compliance.
   - **Zero Hardcoded Secrets**: Passwords, tokens, and API keys must never be committed to source code; runtime secrets are injected via environment variables or secure keychains.
   - **Secure Defaults**: Production builds disable debug flags by default and fail closed on validation errors.

## Reporting Vulnerabilities
Report security issues privately through the repository's security advisory channel without exposing exploit details in public issues.

### Vulnerability reporting route
1. **Preferred**: open a [GitHub Security Advisory](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO/security/advisories/new) (private) against the affected repository — `SigmaOS-ISO` for install/image issues, or the specific `SigmaOS-*` component repo.
2. Include: affected component/version, reproduction steps, impact assessment, and any proposed fix. Do **not** open public issues for unpatched vulnerabilities.
3. Expected response: acknowledgment within 72 hours; triage and severity assignment within 7 days.
4. Coordinated disclosure: fixes are published first, then advisories are made public after users have had a reasonable update window.

### Supported releases & maintenance lifecycle
- **`sigmaos-rolling`** is the only supported release track. It tracks the latest verified ISO build from `SigmaOS-ISO` `main`.
- Each rolling snapshot is supported until the next snapshot ships; there are no long-term-support branches yet.
- Experimental components (`sigpkg`, microkernel research) carry **no security support guarantee** until they meet the promotion gates in [PARITY_MATRIX](PARITY_MATRIX.md).

### Package & component ownership
- Maintenance ownership currently sits with the SigmaOS project maintainers across all `SigmaOS-*` component repos (single-maintainer project).
- Each component's `COMPONENT.toml` records its tier, stability, maturity status, and test evidence — the de-facto ownership/responsibility record until per-component owners are assigned.
- The component's `AGENTS.md` defines build/test obligations (`cargo test --offline`, clippy, fmt) that gate merges.
- CI (`.github/workflows/`) is the release gate: components must pass tests before changes reach `main`; ISO releases must pass build-iso, boot-smoke, installer-e2e, and secureboot-e2e before a rolling snapshot is published.

### Security-fix tracking
- Security fixes land on `main` of the affected repo with a `security:` prefix or linked advisory.
- ISO-level fixes are picked up by the next rolling build automatically; users recover via `sigmaos-snapshot`/`sigmaos-timeshift` if an update introduces a regression.
- `sigmaos-doctor` and `sigmaos-sec-audit` provide local checks for firewall state, disk encryption, Secure Boot status, and pending security updates where supported.

## Capability-Based Security (Added 2026-11)
- **[SigmaOS-pledge-caps](SigmaOS-pledge-caps)** — pledge/unveil-style capability confinement; processes declare required capabilities at startup
- **[SigmaOS-audit-log](SigmaOS-audit-log)** — cryptographically signed audit event journal; tamper-evident log ring with SHA-256 chaining
- **[SigmaOS-crypto-keys](SigmaOS-crypto-keys)** — PKI key management: generate, store, rotate Ed25519/RSA keys under `/etc/sigma/pki`
- **[SigmaOS-wayland-portal](SigmaOS-wayland-portal)** — Wayland XDG portal integration; enforces sandboxed file/screen access for desktop apps
- **[SigmaOS-boot-verify](SigmaOS-boot-verify)** — Measured boot verifier; validates kernel, initramfs, and rootfs hashes against signed manifest before boot
- **[SigmaOS-app-sandbox](SigmaOS-app-sandbox)** — Application sandbox engine; enforces read-only rootfs, network isolation, and per-app capability allowlists
- **[SigmaOS-mount-namespace](SigmaOS-mount-namespace)** — Mount namespace isolation tracker; models per-namespace mount tables and prevents mount conflicts
- **[SigmaOS-process-isolator](SigmaOS-process-isolator)** — Per-process capability and namespace isolation policy manager (PID, net, mount, read-only root)
- **[SigmaOS-oom-guardian](SigmaOS-oom-guardian)** — Out-of-memory policy guard; protects critical system daemons while enforcing deterministic OOM reclamation
- **[SigmaOS-network-filter](SigmaOS-network-filter)** — Stateless packet filter rule engine for ordered TCP/UDP/ICMP Allow/Deny/Log policies
