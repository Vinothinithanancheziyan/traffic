import json
import time
import os

STATS_FILE = "traffic_stats.json"


class GlobalStateBuilder:
    def __init__(self):
        self.state = {}

    def read_local_stats(self):
        """Reads local JSON stats file for the weekend-build prototype."""
        if os.path.exists(STATS_FILE):
            try:
                with open(STATS_FILE, "r") as f:
                    data = json.load(f)
                    junction = data.get("junction_id", "Unknown")
                    self.state[junction] = data
                    return data
            except Exception:
                pass  # File might be written to at the moment
        return None

    def get_global_state(self):
        return self.state


def main():
    builder = GlobalStateBuilder()
    print("Cloud Subscriber Prototype started. Listening for local JSON updates...")
    try:
        while True:
            latest = builder.read_local_stats()
            if latest:
                print(f"Latest State: {builder.get_global_state()}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping...")


if __name__ == "__main__":
    main()
