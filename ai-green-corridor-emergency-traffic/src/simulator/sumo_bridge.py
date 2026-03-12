"""
Stub for SUMO + TraCI integration.

In a full simulation environment like SUMO, we would use TraCI
to set traffic light rules dynamically based on our SignalPlanner.
"""


class SumoBridge:
    def __init__(self, sumo_cmd):
        self.sumo_cmd = sumo_cmd

    def start_simulation(self):
        # traci.start(self.sumo_cmd)
        pass

    def set_traffic_light(self, tls_id, state):
        # traci.trafficlight.setRedYellowGreenState(tls_id, state)
        pass

    def step(self):
        # traci.simulationStep()
        pass

    def stop_simulation(self):
        # traci.close()
        pass


if __name__ == "__main__":
    print("SUMO Bridge Stub")
