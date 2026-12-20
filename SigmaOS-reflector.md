# SigmaOS-reflector

Mirror reflector service for SigmaOS.

## Features

- Mirror management (add, remove, list)
- Mirror scoring and ranking
- Configuration (protocol, country, sort method, keep count)
- Top mirrors selection
- JSON persistence at `$XDG_STATE_HOME/sigmaos/reflector.json`

## CLI

```
sigmaos-reflector update                    Update mirror list
sigmaos-reflector list                      Show current mirrors
sigmaos-reflector add <url> [country]      Add a mirror
sigmaos-reflector remove <url>             Remove a mirror
sigmaos-reflector config                    Show configuration
sigmaos-reflector set-protocol <proto>      Set protocol (https/http/rsync)
sigmaos-reflector set-country <code>       Set country code
sigmaos-reflector set-keep <n>             Set number to keep
sigmaos-reflector top <n>                  Show top N mirrors
sigmaos-reflector path                      Show state path
```

## See Also
- [Registry entry](Component-SigmaOS-reflector)

- [SigmaOS-pacman](SigmaOS-pacman.md)
- [SigmaOS-checkupdates](SigmaOS-checkupdates.md)
