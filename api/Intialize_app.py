from flask import Flask, request, jsonify
from flask_cors import CORS
def get_app():
    app = Flask(__name__)
    CORS(app, resources={r"/api/*": {"origins": "http://127.0.0.1:5500"}})
    return app