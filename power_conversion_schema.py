import json

# Define the load factor schema for DC to AC (inverter) and AC to DC (rectifier) conversions
power_conversion_schema = {
    "description": "Unified load factor schema for power conversion between Direct Current (DC) and Alternating Current (AC) systems including inverter and rectifier operations.",
    "conversions": {
        "DC_to_AC": {
            "device": "Inverter",
            "core_equations": [
                "V_AC(t) = V_DC * sin(\u03c9t) (ideal output)",
                "\u03b7_inverter = P_AC / P_DC",
                "THD_AC = sqrt(\u03a3(Vn^2 for n\u22601)) / V1"
            ],
            "factors": {
                "efficiency_range": "85% - 98%",
                "harmonic_distortion": "Total Harmonic Distortion (THD) must be minimized",
                "voltage_ripple": "Low-pass filtered",
                "phase_synchronization": "Needed for grid-tied systems"
            }
        },
        "AC_to_DC": {
            "device": "Rectifier",
            "core_equations": [
                "V_DC = (2\u221a2 / \u03c0) * V_peak for full-wave",
                "Ripple = (I / (f * C))",
                "\u03b7_rectifier = P_DC / P_AC"
            ],
            "factors": {
                "efficiency_range": "80% - 95%",
                "ripple_filtering": "Capacitor + Inductor or Active Filtering",
                "load_response": "Stabilization via feedback",
                "heat_dissipation": "Critical for diode protection"
            }
        }
    },
    "load_profiles": {
        "resistive": "Constant impedance (e.g., heaters)",
        "inductive": "Current lags voltage (e.g., motors)",
        "capacitive": "Voltage lags current (e.g., UPS input)",
        "non_linear": "Waveform distortion, needs harmonic correction"
    },
    "interoperability": {
        "real_world_use_cases": [
            "Solar panel DC to home AC via inverter",
            "EV charging AC to battery DC via rectifier",
            "Smart grids synchronizing both via hybrid converters"
        ]
    }
}

# Save schema as JSON
conversion_path = "power_conversion_load_factors.json"
with open(conversion_path, "w") as f:
    json.dump(power_conversion_schema, f, indent=2)

print(conversion_path)
