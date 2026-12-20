# SigmaOS-pf-firewall

**Category:** Security  
**License:** GPL-3.0-or-later  
**Rolling release:** Yes

Declarative stateful packet filter and default-deny network policy engine for SigmaOS. Provides rule-based traffic control with priority ordering and stateful connection tracking.

## Rule Model

- `FirewallRule { priority, direction, proto, port, action }`
- Actions: `Allow`, `Deny`
- Directions: `Inbound`, `Outbound`
- Default policy: **Deny all inbound, allow all outbound**

## Tests: 4 AAA

## See Also
- [Registry entry](Component-SigmaOS-pf-firewall)
- [SigmaOS-jails](SigmaOS-jails)
- [SigmaOS-pledge-caps](SigmaOS-pledge-caps)
- [SigmaOS-wayland-portal](SigmaOS-wayland-portal)

## CLI — `sigma-pf`

Rules persist as JSON under `$XDG_STATE_HOME/sigmaos/pf-firewall.json`. Default policy: drop inbound, allow outbound.

```bash
sigma-pf status
sigma-pf add ssh-in 10 in tcp 22 allow --stateful
sigma-pf add web-in 20 in tcp 80 allow
sigma-pf list                        # rules + active flow count
sigma-pf test in tcp 22 flow1        # evaluate packet -> allow|drop
sigma-pf remove web-in
sigma-pf flush                       # clear stateful flows
```

`test` evaluates a packet against rules and the default policy; stateful rules populate flow state for subsequent evaluations within the same invocation.
