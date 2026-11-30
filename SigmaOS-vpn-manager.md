# SigmaOS-vpn-manager

VPN profile and connection management for SigmaOS.

## Features

## Features
- Protocols: WireGuard/OpenVPN/IPsec/custom
- Profiles: endpoint, identity, key_ref (no inline secrets), DNS, split tunnel
- State machine: disconnected/connecting/connected/failed
- Session history with traffic counters
- Per-profile and global kill switch
- JSON persistence: `$XDG_STATE_HOME/sigmaos/vpn-manager.json`

## CLI
`status` `profiles` `add` `remove` `connect` `disconnect` `traffic` `fail` `kill-switch` `path`

## See Also

- [SigmaOS Home](./Home)
