# SigmaOS Apache Superset

Chart and datasource definition manager for SigmaOS analytics workflows.

## Overview

`sigmaos-apache-superset` manages chart definitions (id, title, chart type,
datasource, query) for SigmaOS analytics dashboards. Chart types:
`bar`, `line`, `pie`, `table`, `bignumber`.

State persists as JSON under `$XDG_STATE_HOME/sigmaos/apache-superset.json`
(default `~/.local/state/sigmaos/apache-superset.json`). Backed by the
`sigmaos_apache_superset` library (`SupersetManager`, `SupersetChart`,
`ChartType`), which validates that datasources are non-empty.

- **Category**: bi-analytics
- **Language**: Rust (`#![forbid(unsafe_code)]`)
- **License**: GPL-3.0-or-later

## Commands

| Command | Description |
|---|---|
| `sigmaos-apache-superset list` | List all charts |
| `sigmaos-apache-superset add <id> <title> <kind> <datasource> <query>` | Add a chart |
| `sigmaos-apache-superset get <id>` | Show a chart by id |
| `sigmaos-apache-superset filter <kind>` | Filter charts by type |
| `sigmaos-apache-superset status` | Chart count and state path |

## Library API

- `SupersetChart::new(id, title, chart_type, datasource, query)` — validated constructor
- `SupersetManager::{add_chart, get_chart, list_charts, filter_by_type}`

## Links

- Repository: [AaryanSinghChauhan09/SigmaOS-apache-superset](https://github.com/AaryanSinghChauhan09/SigmaOS-apache-superset)
- [SigmaOS Wiki Staging](https://github.com/AaryanSinghChauhan09/sigmaos-wiki-staging)

## See Also
- [Registry entry](../Component-SigmaOS-apache-superset)
- [Full component guide](../SigmaOS-apache-superset)
- [SigmaOS Home](../Home)
