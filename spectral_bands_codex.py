import json
from pathlib import Path

# Define electromagnetic spectral bands with categories and ranges
spectral_bands_codex = {
    "codex": "Harmonics Codex Injection - Electromagnetic Spectrum",
    "version": "1.0",
    "entries": [
        {
            "band": "Radio Waves",
            "wavelength_range_m": "> 1 m",
            "frequency_range_hz": "< 300 MHz",
            "applications": [
                "Broadcast radio",
                "TV",
                "Navigation",
                "Amateur radio"
            ],
        },
        {
            "band": "Microwaves",
            "wavelength_range_m": "1 m to 1 mm",
            "frequency_range_hz": "300 MHz – 300 GHz",
            "applications": ["Radar", "Satellite", "WiFi", "Microwave ovens"],
        },
        {
            "band": "Infrared",
            "wavelength_range_m": "1 mm to 700 nm",
            "frequency_range_hz": "300 GHz – 430 THz",
            "applications": ["Remote sensing", "Night vision", "Heating", "Fiber optics"],
        },
        {
            "band": "Visible Light",
            "wavelength_range_m": "700 nm – 400 nm",
            "frequency_range_hz": "430 THz – 770 THz",
            "applications": ["Optical perception", "Photosynthesis", "Lasers"],
        },
        {
            "band": "Ultraviolet",
            "wavelength_range_m": "400 nm – 10 nm",
            "frequency_range_hz": "770 THz – 30 PHz",
            "applications": ["Sterilization", "Fluorescence", "Astronomy"],
        },
        {
            "band": "X-Rays",
            "wavelength_range_m": "10 nm – 0.01 nm",
            "frequency_range_hz": "30 PHz – 30 EHz",
            "applications": ["Medical imaging", "Security screening", "Crystallography"],
        },
        {
            "band": "Gamma Rays",
            "wavelength_range_m": "< 0.01 nm",
            "frequency_range_hz": "> 30 EHz",
            "applications": ["Radiotherapy", "Astrophysics", "Nuclear decay observation"],
        },
    ],
}

# Save to a JSON file for external use
output_path = Path("/mnt/data/spectral_bands_codex.json")
with open(output_path, "w") as f:
    json.dump(spectral_bands_codex, f, indent=4)

print(output_path.name)
