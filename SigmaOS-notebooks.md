# SigmaOS notebooks

Notebooks component for SigmaOS.

## Commands

- `list` - List detected Jupyter installations
- `status` - Check Jupyter availability
- `launch` - Launch Jupyter notebooks

## Installation

Requires Jupyter.

## See Also
- [Registry entry](Component-SigmaOS-notebooks)

- [SigmaOS-python](SigmaOS-python/Home) — Python runtime
- [SigmaOS-google-colab](SigmaOS-google-colab/Home) — Google Colab

## CLI — `sigmaos-notebooks`

Jupyter launcher plus dependency-free `.ipynb` analysis via `sigmaos_notebooks` (own JSON parser, no serde).

```bash
sigmaos-notebooks list|status|launch [-- args]   # jupyter/jupyter-lab/jupyter-notebook
sigmaos-notebooks info <file.ipynb>              # nbformat, cell counts, line count
sigmaos-notebooks cells <file.ipynb>             # per-cell type/lines/execution count
sigmaos-notebooks code <file.ipynb>              # concatenated code-cell source
sigmaos-notebooks markdown <file.ipynb>          # concatenated markdown-cell source
```
