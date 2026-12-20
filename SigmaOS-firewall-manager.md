# SigmaOS-firewall-manager

Firewall and network policy management for SigmaOS.

## Features

- **Rules**: Allow/deny/log/reject by protocol, direction, source, destination, port, zone
- **Priority Ordering**: Rules evaluated in priority order
- **Zones**: public, private, trusted, custom zones with per-zone default policies
- **Evaluation**: Packet evaluation against rules with zone defaults
- **Enable/Disable**: Per-rule and global firewall control
- **Rule Metadata**: Description, created timestamp
- **Zone Management**: Add custom zones
- **Statistics**: Total rules, enabled rules, zone count
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/firewall-manager.json`

## CLI

```
sigmaos-firewall-manager add <id> <action> <direction> <protocol> <dest> <port> <zone>
sigmaos-firewall-manager remove <id>
sigmaos-firewall-manager list [zone]
sigmaos-firewall-manager get <id>
sigmaos-firewall-manager enable <id>
sigmaos-firewall-manager disable <id>
sigmaos-firewall-manager evaluate <zone> <dir> <proto> <port> <src>
sigmaos-firewall-manager default-policy <zone> <action>
sigmaos-firewall-manager zones
sigmaos-firewall-manager add-zone <zone>
sigmaos-firewall-manager stats
sigmaos-firewall-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-firewall-manager)

- [SigmaOS-network-config](https://github.com/AaryanSinghChauhan09/SigmaOS-network-config)
- [SigmaOS-web-proxy](https://github.com/AaryanSinghChauhan09/SigmaOS-web-proxy)
- [SigmaOS-seccomp](https://github.com/AaryanSinghChauhan09/SigmaOS-seccomp)
