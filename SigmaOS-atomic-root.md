# SigmaOS-atomic-root

**Category:** Boot  
**License:** GPL-3.0-or-later  
**Rolling release:** Yes

Immutable root filesystem management with A/B boot slots. The inactive slot is updated atomically; the active pointer is flipped in a single rename. On failure, the system boots from the previous slot automatically.

## Slots

| Slot | Description |
|------|-------------|
| A | First root filesystem slot |
| B | Second root filesystem slot |

Active slot is tracked in `SlotManager`. `atomic_switch_root()` flips it safely.

## Commands

`sigma-atomic` persists slot state as JSON under `$XDG_STATE_HOME/sigmaos/atomic-root.json`.

- `sigma-atomic status` — active slot, both slot specs, state path
- `sigma-atomic register <A|B> <path> <hash>` — populate a slot
- `sigma-atomic update <A|B> <path> <hash>` — replace a slot's spec
- `sigma-atomic switch` — atomically switch the active root
- `sigma-atomic verify <A|B> <actual-hash>` — verify a slot's recorded SHA-256

## Tests: 6 AAA

## See Also
- [Registry entry](Component-SigmaOS-atomic-root)
- [SigmaOS-rollback](SigmaOS-rollback)
- [SigmaOS-efi-boot](SigmaOS-efi-boot)
- [SigmaOS-initramfs](SigmaOS-initramfs)
