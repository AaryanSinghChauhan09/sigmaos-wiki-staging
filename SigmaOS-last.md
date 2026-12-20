# SigmaOS-last

> Part of [SigmaOS](https://github.com/AaryanSinghChauhan09) — a modular, rolling-release operating system.

## Overview
`last(1)`-compatible utmp/wtmp session listing. Reads 384-byte utmp
records with an EOF-anchored backwards scan, pairs login/logout
records, detects phantom sessions, and renders the classic
`user line host login - logout (duration)` table — including
`gone - no logout`, `still running`, `crash`, `down`, `system boot`,
`system down`, `new/old time`, and `(to lvl N)` runlevel entries.

Full option surface: `-f/--file`, `-n/--limit` and bare digits,
`-s/--since`, `-t/--until`, `-p/--present` (relative-time parser:
`now`, `today`, `@<epoch>`, `+<dur>`/`-<dur>`, `<N> ago`, strptime
date forms), `-x/--system`, `-a/--hostlast`, `-R/--nohostname`,
`-w/--fullnames`, `-F/--fulltimes`, `-i/--ip`, `-d/--dns`,
`--time-format notime|short|full|iso`, `--help`, `--version`,
`lastb` argv[0] mode, and username/tty operand filters with
glibc-compatible getopt_long semantics (abbreviations, ambiguity,
permutation, `POSIXLY_CORRECT`).

## Verification
Differential-tested byte-identical vs the reference `last` tool
across ~300 option/file combinations on synthetic and real wtmp
corpora — stdout, stderr, and exit codes all match. 11 AAA
integration tests.

## Build & Test
```sh
cargo build
cargo test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

## See Also
- [Registry entry](Component-SigmaOS-last)
- [SigmaOS-utmpdump](SigmaOS-utmpdump.md) — utmp dump/replay tool
- [SigmaOS Home](Home)

---

Repository: [github.com/AaryanSinghChauhan09/SigmaOS-last](https://github.com/AaryanSinghChauhan09/SigmaOS-last)
