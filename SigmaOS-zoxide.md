# SigmaOS-zoxide

Frecency-based directory jumper for SigmaOS — the `z` command that
learns which directories you visit and jumps to the best match.
Inspired by zoxide, a staple of Arch and Omarchy setups.

## Commands

| Command | Description |
|---------|-------------|
| `add <dir>` | Record a directory visit |
| `query <terms...>` | Print matching dirs, best first |
| `query --jump <terms>` | Print only the best match |
| `list` | List all tracked dirs by rank |
| `remove <dir>` | Forget a tracked directory |
| `init <bash\|zsh\|fish>` | Print shell hook snippet |

## How it works

- Database: plain text at `$ZOXIDE_DB`, else
  `$XDG_DATA_HOME/zoxide/db.zo`, else `~/.local/share/zoxide/db.zo`.
- Each line: `count<TAB>last_access<TAB>path`.
- Frecency rank: `count / (hours_since_last + 2)^1.5`.
- `init` emits a snippet that hooks prompt tracking and defines `z()`
  which `cd`s to the best match.

## See Also

- [[SigmaOS-sigma-sh]]
- [[SigmaOS-process-manager]]
- [[SigmaOS-omarchy-menu]]
