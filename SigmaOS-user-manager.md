# SigmaOS-user-manager

**Category:** System  
**License:** GPL-3.0-or-later  
**Rolling release:** Yes

User and group management (`UserDb`, `User`, `Group`) with unique UID enforcement and bidirectional group membership tracking.

## Tests: 6 AAA

## See Also
- [Registry entry](Component-SigmaOS-user-manager)
- [SigmaOS-pledge-caps](SigmaOS-pledge-caps)
- [SigmaOS-audit-log](SigmaOS-audit-log)
- [SigmaOS-jails](SigmaOS-jails)

## CLI — `sigma-user`

User/group database with bidirectional membership sync; state persists as JSON under `$XDG_STATE_HOME/sigmaos/user-manager.json`.

```bash
sigma-user user-add alice 1000 --shell /bin/bash --home /home/alice
sigma-user group-add wheel 10
sigma-user join alice wheel
sigma-user list                 # users + groups
sigma-user groups [alice]       # all groups or one user's memberships
sigma-user remove alice
sigma-user status
```

UIDs must be unique; `join` keeps `user.groups` and `group.members` in sync.
