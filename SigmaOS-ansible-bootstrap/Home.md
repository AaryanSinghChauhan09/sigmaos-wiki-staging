# SigmaOS Ansible Bootstrap

Declarative host configuration management for SigmaOS.

## Overview

SigmaOS Ansible Bootstrap provides playbook-based, declarative configuration of SigmaOS hosts. It manages an inventory of hosts, playbooks composed of module tasks, and validation before application.

## Features

- **Inventory**: Named hosts with SSH targets (user@address:port), pattern resolution (`all`, prefixes)
- **Playbooks**: Named, multi-host playbooks with ordered module tasks
- **Status tracking**: Draft → Ready → Applied / Failed lifecycle
- **Validation**: Playbook tasks and host references verified before apply
- **Persistence**: State saved to `$XDG_STATE_HOME/sigmaos/ansible-bootstrap/`
- **CLI**: `add-host`, `add-playbook`, `add-task`, `validate`, `list`, `hosts`

## Usage

```bash
sigmaos-ansible-bootstrap add-host web1 10.0.0.1 deploy
sigmaos-ansible-bootstrap add-playbook base Base-Setup web1 web2
sigmaos-ansible-bootstrap add-task base "Install nginx" package name=nginx
sigmaos-ansible-bootstrap validate base
```

## See Also
- [SigmaOS Wiki Home](../Home.md)
- [Component Map](../Component-Map.md)
- [Registry entry](../Component-SigmaOS-ansible-bootstrap)
- [Full component guide](../SigmaOS-ansible-bootstrap)
- [SigmaOS Home](../Home)

