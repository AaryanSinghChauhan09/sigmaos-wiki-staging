# SigmaOS-network-manager

**Category:** Networking  
**License:** GPL-3.0-or-later  
**Rolling release:** Yes

Declarative network interface and routing configuration (`NetInterface`, `Route`, `LinkState`) with MTU validation.

## Tests: 6 AAA

## See Also
- [Registry entry](Component-SigmaOS-network-manager)
- [SigmaOS-pf-firewall](SigmaOS-pf-firewall)
- [SigmaOS-wayland-portal](SigmaOS-wayland-portal)
- [SigmaOS-sys-declare](SigmaOS-sys-declare)

## CLI — `sigma-net`

State persists as JSON under `$XDG_STATE_HOME/sigmaos/network-manager.json` (default `~/.local/state/sigmaos/`).

```bash
sigma-net list                                  # interfaces + routes
sigma-net add eth0 10.0.0.5/24 1500             # add interface (down)
sigma-net up eth0 / sigma-net down eth0          # link state
sigma-net route-add 0.0.0.0/0 10.0.0.1 eth0 100  # add route
sigma-net route-remove 0.0.0.0/0                 # remove route
sigma-net status                                 # counts + state path
```
