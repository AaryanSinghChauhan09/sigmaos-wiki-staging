# SigmaOS-kernel

Experimental SigmaOS kernel component covering scheduler, virtual memory,
filesystem interfaces, and syscall boundaries. Its source repository owns
implementation and test status; this page records only checked evidence.

## Links

- [Component source](https://github.com/AaryanSinghChauhan09/SigmaOS-kernel)
- [Component manifest](https://github.com/AaryanSinghChauhan09/SigmaOS-kernel/blob/main/COMPONENT.toml)
- [Central component registry page](https://github.com/AaryanSinghChauhan09/SigmaOS/wiki/Component-SigmaOS-kernel)
- [Central fleet status](https://github.com/AaryanSinghChauhan09/SigmaOS/wiki/Fleet-Status)

## Verified status

- Pledge activation uses an atomic one-time transition. Unveil validation requires canonical absolute paths and supported, non-empty permission sets.
- The separate pledge/unveil policy rejects empty or unknown promise sets and malformed paths. Nested unveil rules select the most-specific matching path.
- Four focused tests for the pledge/unveil implementation passed using a standalone Rust test binary. Thirteen standalone tests passed for the separate pledge/unveil policy module.
- The full `cargo test --offline --lib` run did not finish during compilation on the available host. This Wiki does not claim a full crate test pass or production readiness.

## Integration

Use `COMPONENT.toml` for the machine-readable `provides` and `depends_on`
contract. Check the repository's current CI and release evidence before relying
on an interface or claiming broader kernel functionality.
