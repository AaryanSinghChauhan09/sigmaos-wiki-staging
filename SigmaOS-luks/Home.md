# SigmaOS-luks

- Full component guide: [SigmaOS-luks](../SigmaOS-luks)

LUKS disk encryption manager for SigmaOS.

## Features
- `encrypt <device>` — Encrypt device with LUKS2
- `decrypt <device>` — Decrypt and open LUKS device
- `status` — Show encryption status
- `change-passphrase` — Change LUKS passphrase
- `backup-header` — Backup LUKS header

## Installation
```bash
cryptsetup
sigmaos-luks status
```

## See Also
- [SigmaOS-system-profile](../SigmaOS-system-profile)
- [SigmaOS-snapshot](../SigmaOS-snapshot)
