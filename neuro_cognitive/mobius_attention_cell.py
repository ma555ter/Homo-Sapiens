import json

# Projection of 32-byte cell !i onto Human Wake (unpack) / Sleep (archive) cognitive cycle
def simulate_cognitive_week():
    # 7 days (Z7) x 24 hours (k24) = 168 hours (G168); 3 weeks = 504 hours (M504)
    state = {"phase": 1, "mod_4": 1, "direction": 0, "entropy_arrow": 0}
    trace = []
    for day in range(7):
        # Wake phase (16h unpack -> sensory expansion, dS > 0)
        parity_w = state["phase"] & 1
        state["phase"] = (state["phase"] + 1) if parity_w == 0 else ((state["phase"] * 3) % 7 + 1)
        state["mod_4"] = state["phase"] & 3
        state["direction"] = 0  # unpack (wake)

        # Sleep phase (8h archive -> negentropic synaptic consolidation, entropy_arrow flips)
        parity_s = state["phase"] & 1
        state["entropy_arrow"] ^= parity_s
        state["direction"] = 1  # archive (sleep)
        trace.append({"day_z7": day + 1, "phase": state["phase"], "mod_4": state["mod_4"], "entropy_arrow": state["entropy_arrow"]})
    return {"orbit_G168_days": 7, "macro_cycle_M504_days": 21, "weekly_mobius_trace": trace}

if __name__ == "__main__":
    print(json.dumps(simulate_cognitive_week(), indent=2))
