from fastapi import FastAPI
from schema import SensorData
from mqtt_client import MQTTClient

app = FastAPI()

mqtt_client = MQTTClient()

print("Step 1: App Initialized")
print("Step 2: Schema Loaded")
print("Step 3: MQTT Setup Done")

@app.get("/")
def home():
    return {"message": "Synapti Mesh Backend Running"}

@app.post("/send-data")
def send_data(data: SensorData):
    print("Step 4: Data received from client")

    payload = {
        "device_id": data.device_id,
        "temperature": data.temperature,
        "humidity": data.humidity,
        "status": data.status
    }

    mqtt_client.publish(payload)

    return {
        "message": "Data sent successfully",
        "data": payload
    }