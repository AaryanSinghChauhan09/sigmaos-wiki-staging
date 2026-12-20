# SigmaOS-pm

Universal package manager dispatcher for SigmaOS.

## Features

Auto-detects the host package manager and delegates commands:
- pacman (Arch Linux)
- apt-get (Debian/Ubuntu)
- dnf (Fedora/RHEL)
- zypper (openSUSE)
- xbps-install (Void Linux)
- pkg_add (OpenBSD/FreeBSD)
- emerge (Gentoo)

## Commands

```bash
sigmaos-pm install <pkg>...    # Install packages
sigmaos-pm remove <pkg>...     # Remove packages
sigmaos-pm update              # Update package lists and upgrade
sigmaos-pm search <query>      # Search for packages
sigmaos-pm info <pkg>          # Show package information
sigmaos-pm list                # List installed packages
sigmaos-pm doctor              # Check package manager health
sigmaos-pm which               # Show detected package manager
```

## Package Tracking

Tracks installed packages in the SigmaOS solver DB at
`~/.local/share/sigmaos/pm/repo.json` using sigmaos-pkg-solver.

## See Also
- [Registry entry](Component-SigmaOS-pm)
- [SigmaOS-pkg-solver](SigmaOS-pkg-solver)
- [SigmaOS-pkg-core](SigmaOS-pkg-core)
- [SigmaOS-pacman](SigmaOS-pacman)
- [SigmaOS-apt](SigmaOS-apt)
- [SigmaOS-dnf](SigmaOS-dnf)
- [SigmaOS-emerge](SigmaOS-emerge)
- [SigmaOS-xbps](SigmaOS-xbps)
- [SigmaOS-zypper](SigmaOS-zypper)
- [SigmaOS-pkgsrc](SigmaOS-pkgsrc)
