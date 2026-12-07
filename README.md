# Cuebo on-device model catalog

This repository hosts metadata only. Cuebo downloads GGUF and MLX model files directly
from their upstream model repositories after a user chooses a model. Model
weights are never bundled with the iOS app or stored in this repository.

Each entry in `index.json` has a stable `id`, revision-pinned HTTPS download
URLs, exact byte sizes, and SHA-256 checksums. The app verifies each file before
making a download available to Agents. Keep old IDs stable when updating the catalog.

`models` contains single-file GGUF models from ggml-org. `mlxModels` contains
multi-file MLX models; older Cuebo builds ignore this optional array. The MLX
Qwen3 4B model has a 40,960-token native context according to its pinned
`config.json`. `contextTokens` is Cuebo's default runtime setting and users may
raise it to `nativeContextTokens` if their device has enough memory. Tool-use
quality and large-context performance require real-device testing.

Run `python3 validate.py` before publishing catalog changes.
