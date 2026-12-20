# SigmaOS-tpm

TPM 2.0 utility wrapper for SigmaOS.

## Features
- `status` — Show TPM status
- `clear` — Clear TPM (factory reset)
- `pcr-list` — List PCR banks
- `pcr-read <bank>` — Read PCR values
- `nv-read <index>` — Read NV index
- `nv-write <index> <value>` — Write NV index

## Installation
```bash
tpm2-tools
tpm2_getcap properties-fixed
```

## See Also
- [SigmaOS-secureboot](../SigmaOS-secureboot)
- [SigmaOS-kernel-generic](../SigmaOS-kernel-generic)
- [Registry entry](../Component-SigmaOS-tpm)
- [Full component guide](../SigmaOS-tpm)
- [SigmaOS Home](../Home)

