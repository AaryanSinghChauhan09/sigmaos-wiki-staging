# SigmaOS-audit-log

**Category:** Security  
**License:** GPL-3.0-or-later  
**Rolling release:** Yes

Structured security audit logging with tamper-evident SHA-256 event chaining (`AuditLog`, `AuditEvent`, `verify_chain()`).

## Commands

`sigma-audit` persists events as JSON under `$XDG_STATE_HOME/sigmaos/audit-log.json`.

- `sigma-audit append <kind> <actor> <description...>` — append event (kinds: package, generation, capability, firewall, auth, config, process)
- `sigma-audit list` — list events
- `sigma-audit verify` — verify the hash chain
- `sigma-audit export` — print events as JSON
- `sigma-audit status` — event count, chain validity, state path

## Tests: 6 AAA

## See Also
- [Registry entry](Component-SigmaOS-audit-log)
- [SigmaOS-pledge-caps](SigmaOS-pledge-caps)
- [SigmaOS-pf-firewall](SigmaOS-pf-firewall)
- [SigmaOS-generations](SigmaOS-generations)
