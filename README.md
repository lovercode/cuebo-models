# Cuebo on-device model catalog

This repository hosts metadata only. Cuebo downloads GGUF model files directly
from their upstream model repositories after a user chooses a model. Model
weights are never bundled with the iOS app or stored in this repository.

Each entry in `index.json` has a stable `id`, a revision-pinned HTTPS download
URL, exact byte size, and SHA-256 checksum. The app verifies both before making
a download available to Agents. Keep old IDs stable when updating the catalog.

All three entries are single-file text-only models from ggml-org. Qwen lists a
native 32,768-token context for each. `nativeContextTokens` records that model
capability, while `contextTokens` records Cuebo's conservative runtime setting
(4,096 or 8,192 tokens). The iOS runtime currently caps context at 8,192 tokens.
Tool-use quality must be checked on a real device; catalog inclusion alone does
not guarantee it.

Run `python3 validate.py` before publishing catalog changes.
