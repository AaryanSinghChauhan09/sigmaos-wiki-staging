# SigmaOS-seccomp

Seccomp syscall filter profile management for SigmaOS.

## Features

- **Syscall Lists**: Allow, deny, error syscalls
- **Architectures**: x86_64, x86, ARM, ARM64, MIPS
- **Actions**: Allow, kill, trap, errno, trace, log
- **Profiles**: Create, edit, delete seccomp profiles
- **Default Policy**: Default action for unlisted syscalls
- **Profile Export**: Export to JSON or BPF
- **Profile Import**: Import from JSON or BPF
- **Validation**: Check profile correctness
- **Profile Assignment**: Assign profiles to processes
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/seccomp.json`

## CLI

```
sigmaos-seccomp create-profile <id>
sigmaos-seccomp remove-profile <id>
sigmaos-seccomp list-profiles
sigmaos-seccomp get-profile <id>
sigmaos-seccomp add-syscall <id> <name> <action>
sigmaos-seccomp remove-syscall <id> <name>
sigmaos-seccomp set-default <id> <action>
sigmaos-seccomp assign <id> <pid>
sigmaos-seccomp export <id> <file>
sigmaos-seccomp import <id> <file>
sigmaos-seccomp path
```

## See Also
- [Registry entry](Component-SigmaOS-seccomp)

- [SigmaOS-selinux](https://github.com/AaryanSinghChauhan09/SigmaOS-selinux)
- [SigmaOS-apparmor](https://github.com/AaryanSinghChauhan09/SigmaOS-apparmor)
- [SigmaOS-sandbox](https://github.com/AaryanSinghChauhan09/SigmaOS-sandbox)
