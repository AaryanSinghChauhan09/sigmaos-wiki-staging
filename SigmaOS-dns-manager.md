# SigmaOS-dns-manager

DNS configuration and resolver management for SigmaOS.

## Features

- **DNS Servers**: Configure primary/secondary/tertiary DNS servers
- **Server Types**: DoH, DoT, standard DNS
- **Servers per Interface**: Per-interface DNS configuration
- **Search Domains**: Configure DNS search domains
- **Caching**: Enable/disable DNS caching
- **Cache TTL**: Configure cache time-to-live
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/dns-manager.json`

## CLI

```
sigmaos-dns-manager add-server <interface> <url> [type]
sigmaos-dns-manager remove-server <interface> <url>
sigmaos-dns-manager list-servers [interface]
sigmaos-dns-manager add-search-domain <domain>
sigmaos-dns-manager remove-search-domain <domain>
sigmaos-dns-manager list-search-domains
sigmaos-dns-manager caching [true|false]
sigmaos-dns-manager cache-ttl <seconds>
sigmaos-dns-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-dns-manager)

- [SigmaOS-network-config](https://github.com/AaryanSinghChauhan09/SigmaOS-network-config)
- [SigmaOS-resolver](https://github.com/AaryanSinghChauhan09/SigmaOS-resolver)
- [SigmaOS-dhcp-client](https://github.com/AaryanSinghChauhan09/SigmaOS-dhcp-client)
