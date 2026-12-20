# SigmaOS-vpn-manager

VPN connection management for SigmaOS.

## Features

- **VPN Profiles**: Add/remove VPN connection profiles
- **Protocols**: WireGuard, OpenVPN, IPSec, L2TP
- **Server Configuration**: Host, port, protocol, authentication
- **Connection Status**: Connected, disconnected, connecting
- **Auto-Connect**: Enable/disable auto-connect on network change
- **Split Tunneling**: Configure VPN vs direct routing
- **Statistics**: Bytes transferred, connection duration
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/vpn-manager.json`

## CLI

```
sigmaos-vpn-manager add-profile <id> <protocol> <host> <port>
sigmaos-vpn-manager remove-profile <id>
sigmaos-vpn-manager list-profiles
sigmaos-vpn-manager get-profile <id>
sigmaos-vpn-manager connect <id>
sigmaos-vpn-manager disconnect <id>
sigmaos-vpn-manager status <id>
sigmaos-vpn-manager auto-connect <id> [true|false]
sigmaos-vpn-manager split-tunneling <id> [true|false]
sigmaos-vpn-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-vpn-manager)

- [SigmaOS-network-config](https://github.com/AaryanSinghChauhan09/SigmaOS-network-config)
- [SigmaOS-wireguard](https://github.com/AaryanSinghChauhan09/SigmaOS-wireguard)
- [SigmaOS-openvpn](https://github.com/AaryanSinghChauhan09/SigmaOS-openvpn)
