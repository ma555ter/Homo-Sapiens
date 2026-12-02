import json
import math

HOURS_PER_DAY = 24      # k24 circadian cycle
DAYS_PER_WEEK = 7       # Z7 orbit
WEEK_HOURS = 168        # G168 = 7 * 24
CONSOLIDATION_DAYS = 21 # k21 neuro-plasticity cycle
MACRO_CYCLE_HOURS = 504 # M504 = 21 * 24 = 3 * 168
RESTING_HR_BPM = 72     # 72 Omega resets per minute

def simulate_human_m504():
    # 504-hour macro-cycle tracking cognitive unpack (wake) vs archive (sleep consolidation)
    total_heartbeats_per_hour = RESTING_HR_BPM * 60  # 4320 beats/hour
    omega_beats_per_cycle = RESTING_HR_BPM * MACRO_CYCLE_HOURS  # 36,288 resets per 504h

    # Whole-tone cardiorespiratory coupling (respiration ~ 15.75/min vs heart 72/min -> 7:32, or 63:72 = 7:8)
    cardiac_freq_hz = RESTING_HR_BPM / 60.0  # 1.2 Hz
    respiratory_harmonic_hz = cardiac_freq_hz * (21.0 / 24.0) * 0.25  # ~0.2625 Hz (~15.75 breaths/min)

    return {
        "species": "Homo Sapiens",
        "invariants": {
            "Z7_days": DAYS_PER_WEEK,
            "k21_days": CONSOLIDATION_DAYS,
            "k24_hours": HOURS_PER_DAY,
            "G168_week_hours": WEEK_HOURS,
            "M504_macro_hours": MACRO_CYCLE_HOURS,
            "Omega_resting_bpm": RESTING_HR_BPM
        },
        "rhythms": {
            "cardiac_base_hz": round(cardiac_freq_hz, 4),
            "respiratory_whole_tone_hz": round(respiratory_harmonic_hz, 4),
            "beats_per_hour": total_heartbeats_per_hour,
            "omega_resets_per_504h": omega_beats_per_cycle
        },
        "duality_mode": "Wake (unpack / dS > 0) !i Sleep (archive / negentropic consolidation)"
    }

if __name__ == "__main__":
    print(json.dumps(simulate_human_m504(), indent=2))
