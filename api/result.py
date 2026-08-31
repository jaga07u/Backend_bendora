from flask import jsonify
import json

def message_callback(client, userdata, message):
    global latest_result
    payload = message.payload.decode()
    latest_result = json.loads(payload)

def register_result_routes(app):
    @app.route("/api/result", methods=["GET"])
    def get_result():
        return jsonify(latest_result)