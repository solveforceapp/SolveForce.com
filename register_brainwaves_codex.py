import json
from datetime import datetime

REGISTRY_FILE = "codex_registry_CIF-HG-20250620-001.json"
OUTPUT_FILE = "codex_registry_with_brainwaves.json"

with open(REGISTRY_FILE, "r") as f:
    registry = json.load(f)

brainwave_entry = {
    "module": "Biofield Brainwave Codex",
    "filename": "biofield_brainwaves.codex.json",
    "codex_id": "BBWF-20250626-001",
    "registered_on": datetime.utcnow().isoformat() + "Z",
    "author": "SolveForce Systems",
    "version": "1.0.0",
    "description": "Mapping brainwave frequencies to biological and symbolic states.",
    "tags": [
        "biofield",
        "brainwaves",
        "frequency mapping",
        "LCNH"
    ]
}

registry.setdefault("additional_registrations", []).append(brainwave_entry)

with open(OUTPUT_FILE, "w") as f:
    json.dump(registry, f, indent=4)

print(OUTPUT_FILE)
