# SigmaOS-key-manager

Encryption key lifecycle management for SigmaOS.

## Features

## Features
- Types: symmetric/asymmetric/signature/KEK/DEK
- Algorithms: AES/ChaCha20/RSA/Ed25519/ECDSA
- Material refs only (file/HSM/secret manager) — never inline secrets
- Lifecycle: active/pending-rotation/revoked/expired
- Rotation tracking, expiry, revocation
- JSON persistence: `$XDG_STATE_HOME/sigmaos/key-manager.json`

## CLI
`keys` `usable` `add` `remove` `get` `revoke` `rotate` `expire` `pending-rotation` `stats` `path`

## See Also

- [SigmaOS Home](./Home)
