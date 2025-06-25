import json

openapi_spec = {
    "openapi": "3.0.0",
    "info": {
        "title": "Harmonic Signal Orchestration API",
        "version": "1.0.0",
        "description": (
            "API for orchestrating interactive resonance signals across tectonic, "
            "oceanic, stellar, and biofield harmonics."
        ),
    },
    "paths": {
        "/orchestrate/signal": {
            "post": {
                "summary": "Initiate a harmonic signal orchestration",
                "description": (
                    "Activates and harmonizes signals across specified domains "
                    "(earth, ocean, stellar, neural)."
                ),
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "domain": {
                                        "type": "string",
                                        "enum": ["tectonic", "oceanic", "stellar", "biofield"],
                                        "description": "Select the domain to orchestrate.",
                                    },
                                    "frequency": {
                                        "type": "number",
                                        "description": "Target frequency in Hz to tune and broadcast.",
                                    },
                                    "intensity": {
                                        "type": "number",
                                        "description": "Signal strength or amplitude level.",
                                    },
                                    "coordinates": {
                                        "type": "object",
                                        "properties": {
                                            "lat": {"type": "number"},
                                            "lon": {"type": "number"},
                                        },
                                        "required": ["lat", "lon"],
                                    },
                                },
                                "required": ["domain", "frequency", "coordinates"],
                            }
                        }
                    }
                },
                "responses": {"200": {"description": "Signal orchestration initiated successfully."}}
            }
        },
        "/query/resonance-state": {
            "get": {
                "summary": "Query resonance state of a grid point",
                "description": (
                    "Returns harmonic status and synchrony levels for a given coordinate."
                ),
                "parameters": [
                    {
                        "name": "lat",
                        "in": "query",
                        "required": True,
                        "schema": {"type": "number"},
                    },
                    {
                        "name": "lon",
                        "in": "query",
                        "required": True,
                        "schema": {"type": "number"},
                    },
                ],
                "responses": {
                    "200": {
                        "description": "Current harmonic resonance state retrieved."
                    }
                },
            }
        },
    },
}

if __name__ == "__main__":
    openapi_path = "/mnt/data/harmonic_orchestration_api.json"
    with open(openapi_path, "w") as f:
        json.dump(openapi_spec, f, indent=4)
    print(openapi_path)
