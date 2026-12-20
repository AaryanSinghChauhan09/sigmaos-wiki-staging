# SigmaOS-update

SigmaOS system updater — policy engine for update channels, available
update detection, transactional apply with rollback snapshots, and
migration hooks.

## Commands

```sh
sigmaos-update status        # channel, available/applied counts, reboot flag
sigmaos-update channel <c>   # stable | beta | edge
sigmaos-update check         # count updates on current channel
sigmaos-update list          # list pending updates
sigmaos-update apply <id>    # apply one update (creates snapshot)
sigmaos-update apply-all     # apply all pending channel updates
sigmaos-update rollback <id> # roll back to the update's snapshot
sigmaos-update reboot-needed # exit status reflects pending reboot
```

## Model

- `UpdateKind`: system package, SigmaOS component, migration,
  firmware, dotfiles.
- `Channel`: stable / beta / edge — stable updates are always visible;
  beta/edge only on their channel.
- Every `apply` creates a rollback snapshot; updates with a migration
  script enter `Migrating` state; `requires_reboot` feeds
  `reboot-needed`.

## See Also
- [Registry entry](Component-SigmaOS-update)

- [SigmaOS-update-system](SigmaOS-update-system)
- [SigmaOS-update-notifier](SigmaOS-update-notifier)
- [SigmaOS-checkupdates](SigmaOS-checkupdates)
- [SigmaOS-doctor](SigmaOS-doctor)
