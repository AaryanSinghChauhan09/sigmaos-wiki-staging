# SigmaOS-proxy-manager

System proxy configuration for SigmaOS.

## Features

- **Proxy Types**: HTTP, HTTPS, SOCKS4, SOCKS5
- **Proxy Management**: Add, remove, list, enable/disable proxies
- **System Proxy**: Set system-wide proxy
- **Application Proxies**: Per-application proxy assignments
- **Bypass List**: Configure proxy bypass domains
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/proxy-manager.json`

## CLI

```
sigmaos-proxy-manager add <id> <host> <port> [kind]
sigmaos-proxy-manager remove <id>
sigmaos-proxy-manager list
sigmaos-proxy-manager set-system <proxy-id>
sigmaos-proxy-manager set-app <app-id> <proxy-id>
sigmaos-proxy-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-proxy-manager)

- [SigmaOS-network-config](SigmaOS-network-config.md)
- [SigmaOS-vpn-manager](SigmaOS-vpn-manager.md)
- [SigmaOS-web-proxy](SigmaOS-web-proxy.md)
