# SigmaOS-key-manager

Cryptographic key and certificate management for SigmaOS.

## Features

- **Key Types**: RSA, Ed25519, ECDSA, symmetric keys
- **Key Operations**: Generate, import, export, rotate, revoke
- **Storage**: Encrypted key storage with passphrase
- **Certificates**: Generate CSR, sign, verify, manage trust store
- **Key Metadata**: Creation time, expiration, usage purpose
- **Key Purposes**: SSH, TLS, GPG, file encryption, signing
- **Key Ring**: Organize keys by identity and purpose
- **Expiration**: Automatic expiration and renewal reminders
- **Revocation**: Certificate revocation list management
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/key-manager.json`

## CLI

```
sigmaos-key-manager generate <id> <type> <purpose>
sigmaos-key-manager import <id> <file>
sigmaos-key-manager export <id> <file>
sigmaos-key-manager remove <id>
sigmaos-key-manager list-keys
sigmaos-key-manager get-key <id>
sigmaos-key-manager rotate <id>
sigmaos-key-manager revoke <id>
sigmaos-key-manager path
```

## See Also
- [Registry entry](Component-SigmaOS-key-manager)

- [SigmaOS-openssl](https://github.com/AaryanSinghChauhan09/SigmaOS-openssl)
- [SigmaOS-gnupg](https://github.com/AaryanSinghChauhan09/SigmaOS-gnupg)
- [SigmaOS-pkcs11](https://github.com/AaryanSinghChauhan09/SigmaOS-pkcs11)
