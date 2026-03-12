from typing import Dict, Any


class SignalPlanner:
    def __init__(self):
        # Default green times
        self.default_green_time = 30

    def compute_plan(self, junction_state: Dict[str, Any]) -> Dict[str, str]:
        """
        Compute signal states based on current junction telemetry.

        Rule-based prototype:
        - If emergency == true -> give green to the highest density or
          assumed ambulance lane, red to others.
        - Else -> proportional green based on lane counts.
        """
        if not junction_state:
            return {"lane_0": "RED", "lane_1": "RED", "lane_2": "RED"}

        lane_counts = junction_state.get("lane_counts", [0, 0, 0])
        emergency = junction_state.get("emergency", False)

        signals = {}

        if emergency:
            # Emergency Mode:
            # In a real system, you'd know exactly which lane the EV is in.
            # Here we just set all to GREEN to clear the intersection, or assume lane 1.
            # Let's say we set the lane with highest count to green (assumed EV lane for demo)
            max_lane_idx = (
                lane_counts.index(max(lane_counts)) if sum(lane_counts) > 0 else 0
            )

            for i in range(len(lane_counts)):
                if i == max_lane_idx:
                    signals[f"lane_{i}"] = "GREEN"
                else:
                    signals[f"lane_{i}"] = "RED"
        else:
            # Normal Mode: we might just rotate, but for a static demo state let's just
            # give green to the most congested lane, or yellow if equal.

            # Simplified rotation or proportional allocation logic:
            max_lane_idx = (
                lane_counts.index(max(lane_counts)) if sum(lane_counts) > 0 else 0
            )
            for i in range(len(lane_counts)):
                if i == max_lane_idx:
                    signals[f"lane_{i}"] = "GREEN"
                else:
                    signals[f"lane_{i}"] = "RED"

            if sum(lane_counts) == 0:
                signals = {f"lane_{i}": "YELLOW" for i in range(len(lane_counts))}

        return signals


if __name__ == "__main__":
    planner = SignalPlanner()
    test_state_normal = {"lane_counts": [5, 2, 0], "emergency": False}
    test_state_emergency = {"lane_counts": [1, 1, 0], "emergency": True}

    print("Normal:", planner.compute_plan(test_state_normal))
    print("Emergency:", planner.compute_plan(test_state_emergency))
