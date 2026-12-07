# Cuebo on-device model catalog

This repository hosts metadata only. Cuebo downloads GGUF model files directly
from their upstream model repositories after a user chooses a model. Model
weights are never bundled with the iOS app or stored in this repository.

Each entry in `index.json` has a stable `id`, a revision-pinned HTTPS download
URL, exact byte size, and SHA-256 checksum. The app verifies both before making
a download available to Agents. Keep old IDs stable when updating the catalog.

The first two entries are single-file text-only models from ggml-org. Their
listed context sizes are conservative Cuebo runtime settings, not claims about
the upstream models' maximum context windows. Tool-use quality must be checked
on a real device; catalog inclusion alone does not guarantee it.

Run `python3 validate.py` before publishing catalog changes.
