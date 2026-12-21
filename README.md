# SigmaOS Wiki

## Start Here

SigmaOS is a rolling-release desktop distribution shipped on two base
tracks: an **Arch flagship** image (stock Arch packages and pacman, a
Hyprland/Wayland desktop) and a **Debian trixie** image (XFCE, apt/dpkg,
d-i preseed installer, signed `trixie-sigmaos` overlay). A modular fleet
of `SigmaOS-*` component repositories sits around both.

- **Download**: the shipping images are the rolling releases on
  [SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO/releases)
  — `sigmaos-rolling` (Arch, BIOS + UEFI, split `.part` assets —
  reassemble with `scripts/reassemble-iso.sh` in SigmaOS-ISO; a Secure-Boot-signed
  variant and CA cert are included when signing succeeds) and
  `sigmaos-debian-rolling` (Debian trixie).
- **Install**: Arch track — boot the ISO and run `sigmaos-install`
  (dry-run by default). Debian track — the d-i preseed installs
  unattended; see the ISO repository README / wiki for the verified vs
  experimental boundary.
- **Update**: `sigmaos-update` on Arch installs (pacman-based);
  `unattended-upgrades` + the `trixie-sigmaos` apt overlay on Debian.
- **Component docs**: every `SigmaOS-*` directory below is that
  component's wiki — generated from the repository's actual contents.

## Overview

This repository contains the centralized Wiki staging for SigmaOS, documenting all components, features, and architectural decisions. This Wiki serves as the single source of truth for SigmaOS documentation.

## Component Categories

### Core System Components (Wave 2 — Improved)

- ✅ **[SigmaOS-first-boot](https://github.com/AaryanSinghChauhan09/SigmaOS-first-boot)** — First-run wizard: locale, keyboard, timezone, user, and theme setup (Rust)
- ✅ **[SigmaOS-repo](https://github.com/AaryanSinghChauhan09/SigmaOS-repo)** — Pacman repository management: signing, staging, and publishing packages
- ✅ **[SigmaOS-ISO](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO)** — Live ISO build pipeline producing BIOS/UEFI images with Secure Boot support
- ✅ **[SigmaOS-mirror](https://github.com/AaryanSinghChauhan09/SigmaOS-mirror)** — Mirror management and mirrorlist generation for SigmaOS package servers
- ✅ **[SigmaOS-config-system](https://github.com/AaryanSinghChauhan09/SigmaOS-config-system)** — Declarative configuration system with TOML/JSON/YAML support and schema validation
- ✅ **[SigmaOS-update-system](https://github.com/AaryanSinghChauhan09/SigmaOS-update-system)** — Rolling release update manager with channels, notifications, and safe rollback
- ✅ **[SigmaOS-arch-system-optimizer](https://github.com/AaryanSinghChauhan09/SigmaOS-arch-system-optimizer)** — Post-install Arch tuning: kernel parameters, I/O scheduler, and service hardening
- ✅ **[SigmaOS-build-system](https://github.com/AaryanSinghChauhan09/SigmaOS-build-system)** — Reproducible build system with multi-format package generation and verification
- ✅ **[SigmaOS-devscripts](https://github.com/AaryanSinghChauhan09/SigmaOS-devscripts)** — Developer tooling scripts for building, linting, and releasing SigmaOS components
- ✅ **[SigmaOS-kernel](https://github.com/AaryanSinghChauhan09/SigmaOS-kernel)** — Custom kernel configuration and packaging with SigmaOS-specific patches
- ✅ **[SigmaOS-desktop](https://github.com/AaryanSinghChauhan09/SigmaOS-desktop)** — Hyprland/Wayland desktop meta-package: session, bar, notifications, and defaults

### Desktop Components (Phase 3)

- ✅ **[SigmaOS-theme](https://github.com/AaryanSinghChauhan09/SigmaOS-theme)** — Theme engine and style system for consistent visual identity across SigmaOS desktop
- ✅ **[SigmaOS-network-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-network-manager)** — Network connectivity management: WiFi, Ethernet, VPN, and DNS configuration
- ✅ **[SigmaOS-display-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-display-manager)** — Display server and monitor management: resolution, refresh rate, and multi-display support
- ✅ **[SigmaOS-session-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-session-manager)** — Session lifecycle management: login, logout, suspend, hibernate, and power controls

### Development Tools

- **[VSCode](https://github.com/AaryanSinghChauhan09/SigmaOS-vscode)** - Visual Studio Code integration
- **[Neovim](https://github.com/AaryanSinghChauhan09/SigmaOS-neovim)** - Neovim editor integration
- **[Kate](https://github.com/AaryanSinghChauhan09/SigmaOS-kate)** - Kate text editor
- **[Gedit](https://github.com/AaryanSinghChauhan09/SigmaOS-gedit)** - GNOME text editor
- **[IntelliJ IDEA](https://github.com/AaryanSinghChauhan09/SigmaOS-intellij)** - IntelliJ IDEA IDE

### Language Runtimes

- **[Python](https://github.com/AaryanSinghChauhan09/SigmaOS-python)** - Python runtime and tools
- **[Node.js](https://github.com/AaryanSinghChauhan09/SigmaOS-nodejs)** - Node.js runtime and npm
- **[Rust](https://github.com/AaryanSinghChauhan09/SigmaOS-rust)** - Rust toolchain
- **[Go](https://github.com/AaryanSinghChauhan09/SigmaOS-go)** - Go toolchain
- **[Java](https://github.com/AaryanSinghChauhan09/SigmaOS-java)** - Java runtime and tools

### Virtualization & Containerization

- **[VirtualBox](https://github.com/AaryanSinghChauhan09/SigmaOS-virtualbox)** - VirtualBox VM manager
- **[VMware](https://github.com/AaryanSinghChauhan09/SigmaOS-vmware)** - VMware Workstation
- **[QEMU](https://github.com/AaryanSinghChauhan09/SigmaOS-qemu)** - QEMU emulator
- **[KVM](https://github.com/AaryanSinghChauhan09/SigmaOS-kvm)** - Kernel-based VM
- **[Podman](https://github.com/AaryanSinghChauhan09/SigmaOS-podman)** - Podman containers

### Networking & Remote Access

- **[Syncthing](https://github.com/AaryanSinghChauhan09/SigmaOS-syncthing)** - File synchronization
- **[RustDesk](https://github.com/AaryanSinghChauhan09/SigmaOS-rustdesk)** - Remote desktop

### App Environment

- **[Bottles](https://github.com/AaryanSinghChauhan09/SigmaOS-bottles)** - Windows app compatibility
- **[Lutris](https://github.com/AaryanSinghChauhan09/SigmaOS-lutris)** - Game launcher
- **[Proton](https://github.com/AaryanSinghChauhan09/SigmaOS-proton)** - Steam compatibility layer
- **[Wine](https://github.com/AaryanSinghChauhan09/SigmaOS-wine)** - Wine compatibility layer
- **[Raven](https://github.com/AaryanSinghChauhan09/SigmaOS-raven)** - App streaming
- **[WinBoat](https://github.com/AaryanSinghChauhan09/SigmaOS-winboat)** - Windows container runtime

### DOS & Legacy

- **[ReactOS](https://github.com/AaryanSinghChauhan09/SigmaOS-reactos)** - DOS/legacy compatibility

### Database & Monitoring

- **[PostgreSQL](https://github.com/AaryanSinghChauhan09/SigmaOS-postgresql)** - PostgreSQL database
- **[MySQL](https://github.com/AaryanSinghChauhan09/SigmaOS-mysql)** - MySQL database
- **[MongoDB](https://github.com/AaryanSinghChauhan09/SigmaOS-mongodb)** - MongoDB database
- **[Redis](https://github.com/AaryanSinghChauhan09/SigmaOS-redis)** - Redis cache
- **[Elasticsearch](https://github.com/AaryanSinghChauhan09/SigmaOS-elasticsearch)** - Elasticsearch search
- **[Grafana Loki](https://github.com/AaryanSinghChauhan09/SigmaOS-grafana-loki)** - Log aggregation
- **[Prometheus](https://github.com/AaryanSinghChauhan09/SigmaOS-prometheus)** - Metrics monitoring

### Data Science & Visualization

- **[Altair](https://github.com/AaryanSinghChauhan09/SigmaOS-altair)** - Declarative visualization
- **[Bokeh](https://github.com/AaryanSinghChauhan09/SigmaOS-bokeh)** - Interactive visualization
- **[Matplotlib](https://github.com/AaryanSinghChauhan09/SigmaOS-matplotlib)** - Plotting library
- **[Seaborn](https://github.com/AaryanSinghChauhan09/SigmaOS-seaborn)** - Statistical visualization
- **[Plotly](https://github.com/AaryanSinghChauhan09/SigmaOS-plotly)** - Interactive charts
- **[ggplot2](https://github.com/AaryanSinghChauhan09/SigmaOS-ggplot2)** - Grammar of graphics
- **[PyTorch](https://github.com/AaryanSinghChauhan09/SigmaOS-pytorch)** - Deep learning framework
- **[scikit-learn](https://github.com/AaryanSinghChauhan09/SigmaOS-scikit-learn)** - Machine learning
- **[TensorFlow](https://github.com/AaryanSinghChauhan09/SigmaOS-tensorflow)** - ML/DL framework
- **[Statsmodels](https://github.com/AaryanSinghChauhan09/SigmaOS-statsmodels)** - Statistical modeling
- **[Julia](https://github.com/AaryanSinghChauhan09/SigmaOS-julia)** - Julia language
- **[R](https://github.com/AaryanSinghChauhan09/SigmaOS-r)** - R language
- **[Scala](https://github.com/AaryanSinghChauhan09/SigmaOS-scala)** - Scala language
- **[SQL](https://github.com/AaryanSinghChauhan09/SigmaOS-sql)** - SQL tools
- **[Tableau](https://github.com/AaryanSinghChauhan09/SigmaOS-tableau)** - BI visualization
- **[PowerBI](https://github.com/AaryanSinghChauhan09/SigmaOS-powerbi)** - Business intelligence
- **[Excel](https://github.com/AaryanSinghChauhan09/SigmaOS-excel)** - Spreadsheet analysis
- **[Airbyte](https://github.com/AaryanSinghChauhan09/SigmaOS-airbyte)** - Data integration
- **[Hadoop](https://github.com/AaryanSinghChauhan09/SigmaOS-hadoop)** - Big data processing
- **[Snowflake](https://github.com/AaryanSinghChauhan09/SigmaOS-snowflake)** - Data warehouse
- **[BigQuery](https://github.com/AaryanSinghChauhan09/SigmaOS-bigquery)** - Cloud data warehouse
- **[Looker Studio](https://github.com/AaryanSinghChauhan09/SigmaOS-looker-studio)** - Data visualization
- **[Databricks](https://github.com/AaryanSinghChauhan09/SigmaOS-databricks)** - Data analytics
- **[Fivetran](https://github.com/AaryanSinghChauhan09/SigmaOS-fivetran)** - Data integration
- **[Skyvia](https://github.com/AaryanSinghChauhan09/SigmaOS-skyvia)** - Data integration
- **[SAS](https://github.com/AaryanSinghChauhan09/SigmaOS-sas)** - Statistical analysis
- **[MongoDB Compass](https://github.com/AaryanSinghChauhan09/SigmaOS-mongodb-compass)** - MongoDB GUI
- **[DBeaver](https://github.com/AaryanSinghChauhan09/SigmaOS-dbeaver)** - Database management
- **[Superset](https://github.com/AaryanSinghChauhan09/SigmaOS-superset)** - Business intelligence

### Meta-Components

- **[GUI Toolkit](https://github.com/AaryanSinghChauhan09/SigmaOS-gui-toolkit)** - GUI development framework
- **[GUI Frameworks](https://github.com/AaryanSinghChauhan09/SigmaOS-gui-frameworks)** - GUI framework collection
- **[Agent Skills](https://github.com/AaryanSinghChauhan09/SigmaOS-agent-skills)** - AI agent capabilities
- **[AI Skills](https://github.com/AaryanSinghChauhan09/SigmaOS-ai-skills)** - AI/ML capabilities

### Tools & Utilities

- **[Cline](https://github.com/AaryanSinghChauhan09/SigmaOS-cline)** - CLI tool
- **[CodexCLI](https://github.com/AaryanSinghChauhan09/SigmaOS-codexcli)** - Code generation CLI
- **[Command Code](https://github.com/AaryanSinghChauhan09/SigmaOS-command-code)** - Command execution
- **[CrewAI](https://github.com/AaryanSinghChauhan09/SigmaOS-crewai)** - Multi-agent system
- **[Cryptomator](https://github.com/AaryanSinghChauhan09/SigmaOS-cryptomator)** - File encryption
- **[DeepSeek Coder](https://github.com/AaryanSinghChauhan09/SigmaOS-deepseek-coder)** - AI coding assistant
- **[Draw.io](https://github.com/AaryanSinghChauhan09/SigmaOS-drawio)** - Diagramming tool
- **[Element](https://github.com/AaryanSinghChauhan09/SigmaOS-element)** - Matrix client
- **[Excalidraw](https://github.com/AaryanSinghChauhan09/SigmaOS-excalidraw)** - Hand-drawn diagrams
- **[Free File Sync](https://github.com/AaryanSinghChauhan09/SigmaOS-free-file-sync)** - File synchronization
- **[Hermes Agent](https://github.com/AaryanSinghChauhan09/SigmaOS-hermes-agent)** - AI agent
- **[KDE Connect](https://github.com/AaryanSinghChauhan09/SigmaOS-kdeconnect)** - Device integration
- **[KeePass](https://github.com/AaryanSinghChauhan09/SigmaOS-keepass)** - Password manager
- **[LangChain](https://github.com/AaryanSinghChauhan09/SigmaOS-langchain)** - LLM framework
- **[Local Send](https://github.com/AaryanSinghChauhan09/SigmaOS-localsend)** - Local file sharing
- **[Notepad++](https://github.com/AaryanSinghChauhan09/SigmaOS-notepad-plus-plus)** - Text editor
- **[OpenBoard](https://github.com/AaryanSinghChauhan09/SigmaOS-openboard)** - Interactive whiteboard
- **[OpenClaw](https://github.com/AaryanSinghChauhan09/SigmaOS-openclaw)** - AI agent
- **[Warp](https://github.com/AaryanSinghChauhan09/SigmaOS-warp)** - Terminal emulator

### Creative Tools

- **[VLC](https://github.com/AaryanSinghChauhan09/SigmaOS-vlc)** - Media player
- **[GIMP](https://github.com/AaryanSinghChauhan09/SigmaOS-gimp)** - Image editor
- **[Inkscape](https://github.com/AaryanSinghChauhan09/SigmaOS-inkscape)** - Vector graphics
- **[Darktable](https://github.com/AaryanSinghChauhan09/SigmaOS-darktable)** - Photo workflow
- **[OBS Studio](https://github.com/AaryanSinghChauhan09/SigmaOS-obs-studio)** - Screen recording
- **[Kdenlive](https://github.com/AaryanSinghChauhan09/SigmaOS-kdenlive)** - Video editor
- **[Handbrake](https://github.com/AaryanSinghChauhan09/SigmaOS-handbrake)** - Video transcoder

### Office Suite Components

- **[LibreOffice Draw](https://github.com/AaryanSinghChauhan09/SigmaOS-libreoffice-draw)** - Vector graphics
- **[LibreOffice Impress](https://github.com/AaryanSinghChauhan09/SigmaOS-libreoffice-impress)** - Presentations
- **[LibreOffice Calc](https://github.com/AaryanSinghChauhan09/SigmaOS-libreoffice-calc)** - Spreadsheets
- **[LibreOffice Writer](https://github.com/AaryanSinghChauhan09/SigmaOS-libreoffice-writer)** - Word processing
- **[LibreOffice Base](https://github.com/AaryanSinghChauhan09/SigmaOS-libreoffice-base)** - Database
- **[LibreOffice Math](https://github.com/AaryanSinghChauhan09/SigmaOS-libreoffice-math)** - Equation editor

### Gaming & Entertainment

- **[Steam](https://github.com/AaryanSinghChauhan09/SigmaOS-steam)** - Game platform
- **[Heroic](https://github.com/AaryanSinghChauhan09/SigmaOS-heroic)** - Game launcher
- **[Battle.net](https://github.com/AaryanSinghChauhan09/SigmaOS-battlenet)** - Blizzard launcher
- **[Epic Games](https://github.com/AaryanSinghChauhan09/SigmaOS-epic-games)** - Epic Games launcher
- **[GOG](https://github.com/AaryanSinghChauhan09/SigmaOS-gog)** - GOG Galaxy
- **[Playnite](https://github.com/AaryanSinghChauhan09/SigmaOS-playnite)** - Game library manager
- **[RetroArch](https://github.com/AaryanSinghChauhan09/SigmaOS-retroarch)** - Retro game emulator

## Component Status

### Implemented (128 repositories)

- Core system components — Wave 2 (11) ✅ Phase 2 Complete
- Development tools (10)
- Language runtimes (5)
- Virtualization (5)
- Networking (2)
- App environment (6)
- DOS/legacy (1)
- Database (7)
- Data science (29)
- Meta-components (4)
- Tools (19)
- Creative tools (7)
- Office suite (6)
- Gaming (7)

### Wiki Only (154 components)

All components have Wiki pages in this staging repository. GitHub repositories are being created as rate limits allow.

## Documentation

- **[Development Plan](DEVELOPMENT_PLAN.md)** - Comprehensive development roadmap
- **[Categories](CATEGORIES.md)** - Component categorization
- **[Missing Components](MISSING_COMPONENTS.md)** - Status tracking
- **[Component List](Component-Inventory.md)** - Early implementation inventory (historical; see [Components](Components.md) for the full registry)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

GPL-3.0-or-later

## Per-repository wikis

Each `SigmaOS-<component>/` directory in this repository contains the
wiki pages (`Home.md`, `Architecture.md`, `Development.md`) generated
from that component's actual repository contents.

GitHub requires a repository's wiki to be initialized once via the web
UI (Wiki → "Create the first page") before `.wiki.git` accepts pushes.
Until that one-time step is done per repo, the canonical wiki content
for every component lives here. A sync script (`sync_wikis.py`) can push
these pages to `<repo>.wiki.git` afterwards — it skips and reports repos
whose wikis are not yet initialized.

### Repository coverage

- ~400 `SigmaOS-*` repositories exist on GitHub (all public).
- Wiki pages are staged here for every component directory.
- Newly created component repos get wikis enabled automatically; run
  `sync_wikis.py` after their first-page init to populate them.
- Pending GitHub repo-creation rate limit: `ultralight`, `wails`,
  `waydroid`, `webview`, `wxpython`, `wxwidgets` (staged pages ready).
