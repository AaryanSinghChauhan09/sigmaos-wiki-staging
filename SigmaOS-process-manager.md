# SigmaOS-process-manager

**Category:** System  
**License:** GPL-3.0-or-later  
**Rolling release:** Yes

Process lifecycle supervision with restart policies (`Never`, `Always`, `OnFailure`) and max-restart enforcement.

## Tests: 6 AAA

## See Also
- [Registry entry](Component-SigmaOS-process-manager)
- [SigmaOS-jails](SigmaOS-jails)
- [SigmaOS-pledge-caps](SigmaOS-pledge-caps)
- [SigmaOS-generations](SigmaOS-generations)

## CLI — `sigma-pm`

Supervised process registry; state persists as JSON under `$XDG_STATE_HOME/sigmaos/process-manager.json`.

```bash
sigma-pm register nginx /usr/sbin/nginx -g "daemon off;" --policy always --max 5
sigma-pm start nginx
sigma-pm exit nginx 1          # reports exit; restart policy decides next state
sigma-pm status nginx          # state + restart count
sigma-pm list / sigma-pm status-all
```

Restart policies: `never`, `always`, `onfailure` (restart only on non-zero exit).
