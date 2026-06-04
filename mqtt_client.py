import paho.mqtt.client as mqtt
import json
from config import MQTT_BROKER, MQTT_PORT, MQTT_TOPIC, CLIENT_ID

class MQTTClient:
    def __init__(self):
        self.client = mqtt.Client(client_id=CLIENT_ID)
        self.client.connect(MQTT_BROKER, MQTT_PORT, 60)
        self.client.loop_start()

        print("MQTT client started")

    def publish(self, data: dict):
        payload = json.dumps(data)
        result = self.client.publish(MQTT_TOPIC, payload)

        if result[0] == 0:
            print("Data sent:", payload)
        else:
            print("Failed to send MQTT message")