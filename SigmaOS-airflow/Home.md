# SigmaOS-airflow

Minimal DAG runner for SigmaOS — data engineering component.

## Overview

SigmaOS-airflow — minimal DAG runner for SigmaOS.

## Layout

- DAGs: `$SIGMAOS_AIRFLOW_DAGS` (default `~/.local/share/sigmaos/airflow/dags/<name>/run.sh`)
- State: `$SIGMAOS_AIRFLOW_STATE` (default `~/.local/state/sigmaos/airflow/<name>.state`)

## Commands

| Command | Description |
|---|---|
| `sigmaos-airflow list` | List available DAGs |
| `sigmaos-airflow run <name>` | Run a DAG's `run.sh` and record state |
| `sigmaos-airflow status` | Show recorded run state for all DAGs |
| `sigmaos-airflow paths` | Show DAG/state directories |

DAG names must match `[a-zA-Z0-9_-]+` (max 64 chars); path traversal is rejected.

## Links

- Repository: [AaryanSinghChauhan09/SigmaOS-airflow](https://github.com/AaryanSinghChauhan09/SigmaOS-airflow)

## See Also
- [Registry entry](../Component-SigmaOS-airflow)
- [Full component guide](../SigmaOS-airflow)
- [SigmaOS Home](../Home)
