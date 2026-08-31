from flask import Flask, request, jsonify
import json
from AWSIoTPythonSDK.MQTTLib import AWSIoTMQTTClient
from flask_cors import CORS
from data import register_data_routes
from result import register_result_routes
# from result import register_result_routes
from Intialize_app import get_app
import os
# app = Flask(__name__)
# CORS(app, resources={r"/api/*": {"origins": "http://127.0.0.1:5500"}})

# --- AWS IoT Config ---
# client_id = "Task_1"
# endpoint = "as10j2mi6tahl-ats.iot.eu-north-1.amazonaws.com"
# root_ca = "AmazonRootCA1.pem"
# private_key = "private.pem.key"
# certificate = "certificate.pem.crt"

# mqtt_client = AWSIoTMQTTClient(client_id)
# mqtt_client.configureEndpoint(endpoint, 8883)
# mqtt_client.configureCredentials(root_ca, private_key, certificate)
# mqtt_client.connect()

# # Store latest AI result
# latest_result = {"message": "No result yet"}

# def message_callback(client, userdata, message):
#     global latest_result
#     payload = message.payload.decode()
#     latest_result = json.loads(payload)

# # Subscribe to Lambda result topic
# mqtt_client.subscribe("iot/sensor/result", 1, message_callback)

# @app.route("/api/data", methods=["POST"])
# def receive_data():
#     data = request.get_json()
#     mqtt_client.publish("iot/sensor/data", json.dumps(data), 1)
#     return jsonify({"message": "Data sent to cloud!"})

# @app.route("/api/result", methods=["GET"])
# def get_result():
#     return jsonify(latest_result)
app = get_app()
register_data_routes(app)
register_result_routes(app)
if __name__ == "__main__":
   app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

