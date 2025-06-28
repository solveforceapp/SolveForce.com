import json
from pathlib import Path

# Define the content for the magnet_chain.json file
magnet_chain_content = {
    "chain_name": "MagnetChain",
    "description": (
        "The Magnet Chain links the force of attraction and repulsion through all harmonic, "
        "informational, and energetic systems. It aligns fields, structures coherence, and orients "
        "directional data with polarity, binding symbolic and physical elements through magnetic resonance."
    ),
    "references": [
        "iron_chain.json",
        "ground_chain.json",
        "earth_chain.json",
        "anchor_chain.json"
    ],
    "key_elements": {
        "magnetism": {
            "natural_sources": [
                "Lodestone (magnetite)",
                "Earth’s geomagnetic field"
            ],
            "synthetic_sources": [
                "Electromagnets",
                "Rare-earth magnets",
                "Magnetic coils and inductors"
            ],
            "applications": [
                "Navigation",
                "Data storage",
                "Signal modulation",
                "Medical imaging (MRI)"
            ]
        },
        "symbolism": {
            "etymology": "Greek 'magnētis [lithos]' meaning 'Magnesian stone'",
            "conceptual_roles": [
                "Attraction/repulsion",
                "Alignment",
                "Resonance",
                "Polarity and direction"
            ]
        }
    },
    "integration": {
        "fields_aligned": [
            "Electromagnetic spectrum",
            "Biofield synchronization",
            "Semantic polarization",
            "Digital signal orientation"
        ],
        "logic": "Magnets enable orientation and guidance across systems by interpreting forces, aligning with frequencies, and creating coherence across domains"
    },
    "status": "active",
    "version": "1.0.0"
}

# Define the file path
magnet_chain_path = Path("/mnt/data/magnet_chain.json")

# Write the content to the file
with open(magnet_chain_path, "w") as file:
    json.dump(magnet_chain_content, file, indent=4)

# Return the file path for user access
print(magnet_chain_path.name)
