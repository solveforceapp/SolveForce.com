import json

# Load the previous CODECS \u2194 CODEX glossary
with open("codecs_codex_reference_network.json", "r") as f:
    data = json.load(f)

# Add references to governing bodies and compliance protocols
standard_protocol_references = {
    "CODECS_REFERENCE": {
        "governing_bodies": [
            {
                "organization": "ISO",
                "standard": "ISO/IEC 11172-3 (MPEG-1 Audio Layer 3)",
                "description": "Standard for MP3 audio compression"
            },
            {
                "organization": "ITU-T",
                "standard": "H.264 / H.265",
                "description": "Video compression standards (AVC / HEVC)"
            },
            {
                "organization": "IETF",
                "standard": "RFC 6716 (Opus Codec)",
                "description": "Audio codec standardized for Internet use"
            },
            {
                "organization": "W3C",
                "standard": "WebCodecs API",
                "description": "Standardized API for codec interaction in browsers"
            }
        ]
    },
    "CODEX_REFERENCE": {
        "governing_bodies": [
            {
                "organization": "ISO",
                "standard": "ISO 639-1/2/3",
                "description": "Standard for language codes"
            },
            {
                "organization": "Unicode Consortium",
                "standard": "Unicode Standard v15.0",
                "description": "Standard for character representation and encoding"
            },
            {
                "organization": "IETF",
                "standard": "BCP 47 (RFC 5646)",
                "description": "Best current practice for language tags"
            },
            {
                "organization": "W3C",
                "standard": "HTML5 & RDFa",
                "description": "Standards for structured semantic content on the web"
            }
        ]
    },
    "RELATIONAL_NETWORK": {
        "governing_frameworks": [
            {
                "organization": "ISO/IEC JTC 1",
                "scope": "International standards for information technology",
                "notes": "Governs the interoperability between compression algorithms and semantic web integration"
            },
            {
                "organization": "IEEE",
                "scope": "Standardization for signal processing and neural communications",
                "notes": "Used in integration of CODEC and CODEX into neural network and sensory feedback protocols"
            },
            {
                "organization": "NIST",
                "scope": "Cybersecurity frameworks and cryptographic standards",
                "notes": "Applies to lexical encryption in CODEX and secure transmission in CODECS"
            }
        ]
    }
}

# Merge protocol references into the original data
for key in standard_protocol_references:
    if key in data:
        data[key]["compliance_references"] = standard_protocol_references[key]

# Save the updated version
output_path = "codecs_codex_compliance_reference.json"
with open(output_path, "w") as f:
    json.dump(data, f, indent=4)

print(output_path)
