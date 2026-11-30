# SigmaOS-sysctl

Kernel runtime parameter management for SigmaOS.

## Features

## Features
- Dotted-name parameters (`net.ipv4.ip_forward`)
- Type validation: string/integer/boolean with bounds
- Persistent vs transient parameters
- Prefix-filtered listing
- JSON persistence: `$XDG_STATE_HOME/sigmaos/sysctl.json`

## CLI
`get` `set` `list [prefix]` `remove` `path`

## See Also

- [SigmaOS Home](./Home)
