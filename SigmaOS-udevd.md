# SigmaOS-udevd

Device event daemon and rule engine for SigmaOS.

## Features

## Features
- Device registry: path, subsystem, driver, attributes
- Events: add/remove/change/bind/unbind/coldplug
- Rules match subsystem/kernel/attr/driver/action
- Actions: mode/owner/group, symlinks, program hooks
- Priority ordering; bounded event log
- JSON persistence: `$XDG_STATE_HOME/sigmaos/udevd.json`

## CLI
`devices` `get` `add-device` `remove-device` `event` `rules` `add-rule` `remove-rule` `start` `stop` `path`

## See Also

- [SigmaOS Home](./Home)
