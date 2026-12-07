import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlparse

catalog = json.loads(Path(__file__).with_name("index.json").read_text())
assert catalog["schemaVersion"] == 1
seen = set()
for model in catalog["models"]:
    assert set(model) == {"id", "name", "summary", "fileName", "url", "source", "sizeBytes", "sha256", "contextTokens", "nativeContextTokens", "maxOutputTokens", "supportsImageInput"}
    assert model["id"] not in seen
    assert len(model["id"]) <= 100
    assert re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?", model["id"])
    assert ".." not in model["id"]
    seen.add(model["id"])
    assert model["fileName"].endswith(".gguf")
    assert urlparse(model["url"]).scheme == "https"
    assert urlparse(model["url"]).hostname == "huggingface.co"
    assert model["sizeBytes"] > 0
    assert len(bytes.fromhex(model["sha256"])) == hashlib.sha256().digest_size
    assert 0 < model["maxOutputTokens"] < model["contextTokens"]
    assert model["contextTokens"] <= model["nativeContextTokens"]
print(f"Validated {len(seen)} models")
