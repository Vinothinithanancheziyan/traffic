import json
import time
import os

STATS_FILE = "traffic_stats.json"

SCENARIOS = {
    "normal": {
        "J1": {"lane_counts": [3, 1, 0], "emergency": False},
        "J2": {"lane_counts": [2, 5, 2], "emergency": False},
        "J3": {"lane_counts": [0, 2, 4], "emergency": False},
    },
    "emergency_j1": {
        "J1": {"lane_counts": [2, 1, 0], "emergency": True},
        "J2": {"lane_counts": [1, 1, 1], "emergency": False},
        "J3": {"lane_counts": [0, 0, 0], "emergency": False},
    },
    "emergency_corridor": {
        "J1": {"lane_counts": [1, 0, 0], "emergency": True},
        "J2": {"lane_counts": [10, 1, 1], "emergency": True},
        "J3": {"lane_counts": [0, 5, 1], "emergency": True},
    }
}

def run_scenario(name):
    if name not in SCENARIOS:
        print(f"Scenario {name} not found.")
        return

    print(f"Applying scenario: {name}")
    state = SCENARIOS[name]
    
    # Add timestamps
    for jid in state:
        state[jid]["timestamp"] = time.time()
        state[jid]["junction_id"] = jid

    with open(STATS_FILE, "w") as f:
        json.dump(state, f)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", default="normal", choices=SCENARIOS.keys())
    args = parser.parse_args()
    
    run_scenario(args.scenario)
