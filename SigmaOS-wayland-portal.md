# SigmaOS-wayland-portal

**Category:** Desktop  
**License:** GPL-3.0-or-later  
**Rolling release:** Yes

Sandboxed desktop portal. Applications inside SigmaOS jails communicate with the portal broker instead of accessing system resources directly.

## Supported Interfaces

| Request | Description |
|---------|-------------|
| `FileChooser` | Show a file picker dialog |
| `Notification` | Post a system notification |
| `ScreenCapture` | Request a screen capture session |
| `ClipboardRead` | Read clipboard content |

## Tests: 6 AAA

## See Also
- [Registry entry](Component-SigmaOS-wayland-portal)
- [SigmaOS-jails](SigmaOS-jails)
- [SigmaOS-pledge-caps](SigmaOS-pledge-caps)
- [SigmaOS-pf-firewall](SigmaOS-pf-firewall)

## CLI — `sigma-portal`

Dispatches one `PortalRequest` per invocation through `PortalBroker` and prints the `PortalResponse` as JSON. `--socket PATH` is accepted for forward compatibility.

```bash
sigma-portal status
sigma-portal notify "Build done" "all tests pass" --urgency critical
sigma-portal chooser "Open file" --multiple --filter txt
sigma-portal capture monitor|window|region
sigma-portal clipboard
```

Requests: `FileChooser`, `Notification`, `ScreenCapture`, `ClipboardRead`. Headless mode returns `Cancelled` for chooser requests.
