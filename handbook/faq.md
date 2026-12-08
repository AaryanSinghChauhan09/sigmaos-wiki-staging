# Frequently asked questions

## Is SigmaOS Debian-based?

No. SigmaOS is Arch-based (rolling release) with a curated SigmaOS overlay
repository (`repo.sigmaos`), similar to how Manjaro and EndeavourOS relate
to Arch. If you need `apt`, see the [Debian migration notes](from-debian.md).

## How do I update SigmaOS?

Run `sigmaos-update` from a terminal, or use your desktop's update entry.
It wraps `pacman -Syu` with pre-flight checks (free-space guard, stay-awake,
notification on completion). Security-only updates can be enabled via a
systemd timer (`sigmaos-security-update.timer`).

## Can I install Debian packages (.deb)?

Not natively — SigmaOS uses pacman. The `sigmaos-apt`/`sigmaos-dpkg`
components exist for Debian-format tooling and future hybrid use, but the
supported path is `yay`/`paru` for AUR software.

## Does SigmaOS use systemd?

Yes. SigmaOS uses systemd as its init system; services for SigmaOS
components ship proper systemd units.

## Where are my files?

Standard Linux locations apply (`~/`, `/etc`, `/var`). SigmaOS-specific
configuration lives under `~/.config/` (Hyprland, waybar, etc.) and
`/usr/share/omarchy/` for read-only defaults shipped by the `omarchy-*`
packages.

## How do I report a bug?

Open an issue on the project's GitHub repository with your SigmaOS version
(`sigmaos-version` or check `/etc/os-release`), hardware summary, and steps
to reproduce. For security issues, see `SECURITY.md` — do not file public
issues for unpatched vulnerabilities.
