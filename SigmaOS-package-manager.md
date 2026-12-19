# SigmaOS package manager

The package manager provides an explicit APT/pacman backend interface, deterministic memory backend, transaction engine, and CLI. It is Alpha; the legacy query facade still uses pacman and rollback is best-effort. Host package mutations were not used in CI.

- Connections: SigmaOS-apt-get, SigmaOS-dpkg, SigmaOS-pacman, and SigmaOS fleet registry.
- Verification: 79 offline tests, clippy, build, formatting, shell and dependency checks, plus fleet CI passed.
- Details, agent rules, and roadmap: [repository GITHUB-WIKI.md](https://github.com/AaryanSinghChauhan09/SigmaOS-package-manager/blob/main/GITHUB-WIKI.md).

## See Also

- [Registry entry](Component-SigmaOS-package-manager.md)
- [Sub-wiki home](SigmaOS-package-manager/Home)
- [SigmaOS Home](Home)
