from flask import Flask, request, jsonify
import json
# --- AWS IoT Config ---
from mqtt_setup import get_mqtt_client
from Intialize_app import get_app
from flask_cors import CORS
from result import message_callback
app=get_app()
mqtt_client = get_mqtt_client()
mqtt_client.connect()
latest_result={"message":"message not yet"}

# Subscribe to Lambda result topic
mqtt_client.subscribe("iot/sensor/result", 1, message_callback)

def register_data_routes(app):
    @app.route("/api/data", methods=["POST"])
    def receive_data():
        data = request.get_json()
        mqtt_client.publish("iot/sensor/data", json.dumps(data), 1)
        return jsonify({"message": "Data sent to cloud!"})
# def register_result_routes(app):
#     @app.route("/api/result", methods=["GET"])
#     def get_result():
#         return jsonify(latest_result)
