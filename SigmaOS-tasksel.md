# SigmaOS-tasksel

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
SigmaOS component tasksel — tasksel-compatible task selection: .desc task definitions (Task/Relevance/Section/Description), relevance ordering, task-<name> pseudo-package resolution to apt-get argv, installed-task state

## Usage
```bash
tasksel list [SECTION]     # tasks by relevance, or one section
tasksel show TASK          # full description + pseudo-package
tasksel search QUERY       # match name/description/section
tasksel install TASK...    # print the apt-get argv
tasksel state [FILE]       # show recorded installed-task state
```

## Build & Test
```sh
cargo build
cargo test
```

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-tasksel](https://github.com/AaryanSinghChauhan09/SigmaOS-tasksel)

## See Also

- [Registry entry](Component-SigmaOS-tasksel.md)
- [Sub-wiki home](SigmaOS-tasksel/Home)
- [SigmaOS Home](Home)
