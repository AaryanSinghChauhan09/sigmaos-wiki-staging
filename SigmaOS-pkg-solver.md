# SigmaOS-pkg-solver

Dependency solver for SigmaOS package management.

## CLI Commands

### solve
Compute an install plan for given roots.
```bash
sigmaos-pkg-solver --repo repo.json solve <roots...> [--json] [--held <pkg>]
```

### explain
Dry-run explanation of candidate selection.
```bash
sigmaos-pkg-solver --repo repo.json explain <root>
```

### why
Explain why a package is installed (reverse dependency).
```bash
sigmaos-pkg-solver --repo repo.json why <package>
```

### list
List all installed packages.
```bash
sigmaos-pkg-solver --repo repo.json list
```

### info
Show package metadata.
```bash
sigmaos-pkg-solver --repo repo.json info <package>
```

### search
Search packages by name or description (like `pacman -Ss` / `apt-cache search`).
```bash
sigmaos-pkg-solver --repo repo.json search <query> [--installed] [--repo]
```

### add
Add a package to the repository (reads JSON from stdin or file).
```bash
echo '{"name":"foo","version":"1.0",...}' | sigmaos-pkg-solver --repo repo.json add --stdin --installed
sigmaos-pkg-solver --repo repo.json add --file pkg.json [--installed]
```

### remove
Remove a package from the repository (like `pacman -R`).
```bash
sigmaos-pkg-solver --repo repo.json remove <package> [--recursive] [--dry-run]
```
- `--recursive` / `-r`: Also remove dependencies that are no longer needed (like `pacman -Rs`)
- `--dry-run`: Show what would be removed without actually removing

The command checks for reverse dependencies and refuses to remove a package if other installed packages depend on it (unless `--recursive` is used).

### check
Check system consistency (like `pacman -Qk`).
```bash
sigmaos-pkg-solver --repo repo.json check [package] [--deps] [--files]
```
- `package`: Check specific package only (optional)
- `--deps`: Check for missing dependencies only
- `--files`: Check for file conflicts (placeholder)

Reports missing dependencies and other consistency issues.

## Repository Format

JSON file with structure:
```json
{
  "candidates": [Package...],
  "installed": [Package...],
  "held": ["package-name", ...]
}
```

Package record:
```json
{
  "name": "package-name",
  "version": "1.0",
  "arch": "x86_64",
  "description": "Package description",
  "depends": ["dep1", "dep2"],
  "provides": ["virtual-pkg"],
  "conflicts": ["conflicting-pkg"],
  "installed": true
}
```

## See Also
- [Registry entry](Component-SigmaOS-pkg-solver)
- [SigmaOS-pkg-core](SigmaOS-pkg-core)
- [SigmaOS-pm](SigmaOS-pm)
- [SigmaOS-pacman](SigmaOS-pacman)
- [SigmaOS-apt](SigmaOS-apt)
