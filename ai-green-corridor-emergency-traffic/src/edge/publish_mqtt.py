import json
import paho.mqtt.client as mqtt  # type: ignore

# This is a stub for real MQTT integration.
# In the minimal prototype, we write to a local file instead.


class MQTTPublisher:
    def __init__(self, broker_url="localhost", port=1883, topic="traffic/j1/stats"):
        self.broker_url = broker_url
        self.port = port
        self.topic = topic
        self.client = mqtt.Client()

    def connect(self):
        try:
            self.client.connect(self.broker_url, self.port, 60)
            self.client.loop_start()
            print(f"Connected to MQTT Broker at {self.broker_url}")
        except Exception as e:
            print(f"Failed to connect to MQTT broker: {e}")

    def publish(self, data: dict):
        payload = json.dumps(data)
        self.client.publish(self.topic, payload)

    def disconnect(self):
        self.client.loop_stop()
        self.client.disconnect()


if __name__ == "__main__":
    # Test publisher
    pub = MQTTPublisher()
    pub.connect()

    dummy_data = {"junction_id": "J1", "lane_counts": [2, 5, 1], "emergency": True}
    pub.publish(dummy_data)
    print("Published dummy data.")
    pub.disconnect()
