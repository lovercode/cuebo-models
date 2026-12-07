import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

catalog = json.loads(Path(__file__).with_name("index.json").read_text())
assert catalog["schemaVersion"] == 1
seen = set()
for model in catalog["models"]:
    assert set(model) == {"id", "name", "summary", "fileName", "url", "source", "sizeBytes", "sha256", "contextTokens", "maxOutputTokens", "supportsImageInput"}
    assert model["id"] not in seen
    seen.add(model["id"])
    assert model["fileName"].endswith(".gguf")
    assert urlparse(model["url"]).scheme == "https"
    assert urlparse(model["url"]).hostname == "huggingface.co"
    assert model["sizeBytes"] > 0
    assert len(bytes.fromhex(model["sha256"])) == hashlib.sha256().digest_size
    assert 0 < model["maxOutputTokens"] < model["contextTokens"]
print(f"Validated {len(seen)} models")
