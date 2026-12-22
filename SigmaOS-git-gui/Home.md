# SigmaOS Git GUI

Terminal git client session and repository manager for SigmaOS.

## Overview

Terminal git client session and repository manager for SigmaOS

## Features

- **Sessions**: Open/close git sessions bound to repository paths
- **State machine**: Idle → Browsing → Reviewing → Committing → Pushing
- **Bookmarks**: Named repository bookmarks with pinning
- **Persistence**: Bookmarks saved to `$XDG_STATE_HOME/sigmaos/git-gui/`
- **CLI**: `open`, `bookmark`, `list`

## Usage

```bash
sigmaos-git-gui open work ~/src/myrepo
sigmaos-git-gui bookmark main ~/src/myrepo pinned
sigmaos-git-gui list
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [Registry entry](../Component-SigmaOS-git-gui)
- [Full component guide](../SigmaOS-git-gui)
- [SigmaOS Home](../Home)

