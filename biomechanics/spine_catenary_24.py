import json
import math

# 24 movable human vertebrae: 7 cervical + 12 thoracic + 5 lumbar = 24 (k24)
VERTEBRAE_TOTAL = 24
CERVICAL = 7   # Z7
THORACIC = 12  # 12 deg Gaudí arch tilt
LUMBAR = 5
GRAVITY_MS2 = 9.80665

def compute_spinal_catenary(body_mass_kg: float = 75.0, pelvic_tilt_deg: float = 12.0):
    # Catenary arch equilibrium y = a * cosh(x / a) scaled to 24 movable segments
    a_param = 21.0 / 24.0  # Whole-tone 7/8 geometric aspect ratio
    axial_load_n = body_mass_kg * 0.62 * GRAVITY_MS2  # Upper body mass (~62%)
    shear_l5_s1_n = axial_load_n * math.sin(math.radians(pelvic_tilt_deg))
    compression_l5_s1_n = axial_load_n * math.cos(math.radians(pelvic_tilt_deg))

    return {
        "movable_vertebrae_k24": VERTEBRAE_TOTAL,
        "segments": {"cervical_Z7": CERVICAL, "thoracic_12": THORACIC, "lumbar": LUMBAR},
        "gaudi_arch_ratio": round(a_param, 4),
        "pelvic_tilt_deg": pelvic_tilt_deg,
        "L5_S1_compression_N": round(compression_l5_s1_n, 2),
        "L5_S1_shear_N": round(shear_l5_s1_n, 2)
    }

if __name__ == "__main__":
    print(json.dumps(compute_spinal_catenary(), indent=2))
