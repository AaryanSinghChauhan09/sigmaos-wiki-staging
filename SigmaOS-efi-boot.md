# SigmaOS-efi-boot

**Category:** Boot  
**License:** GPL-3.0-or-later  
**Rolling release:** Yes

Unified EFI boot entry manager with generation-aware ordering. Maintains `BootEntry` records (label + EFI path + cmdline). Exactly one entry is active. Integrates with SigmaOS rollback generation management.

## API

- `add_entry(BootEntry)` — add entry (labels must be unique; first is auto-activated)
- `remove_entry(label)` — remove non-active entry
- `set_active(label)` — switch active boot entry
- `active_entry()` — get the currently active entry
- `entries()` — all entries in registration order

## Commands

`sigma-efi` persists boot entries as JSON under `$XDG_STATE_HOME/sigmaos/efi-boot.json`. The active entry cannot be removed until another is activated.

- `sigma-efi add <label> <path> [cmdline...]` — add a boot entry (first is auto-activated)
- `sigma-efi remove <label>` — remove a non-active entry
- `sigma-efi active <label>` — set the active boot entry
- `sigma-efi list` — list entries (`*` marks active)
- `sigma-efi status` — active entry, count, state path

## Tests: 6 AAA

## See Also
- [Registry entry](Component-SigmaOS-efi-boot)
- [SigmaOS-atomic-root](SigmaOS-atomic-root)
- [SigmaOS-rollback](SigmaOS-rollback)
- [SigmaOS-initramfs](SigmaOS-initramfs)
