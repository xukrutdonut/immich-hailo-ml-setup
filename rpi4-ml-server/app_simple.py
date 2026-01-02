"""Servidor ML Immich SIMPLE - Sin Hailo por ahora"""
from flask import Flask, request, jsonify
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ImmichML")

app = Flask(__name__)

@app.route('/ping', methods=['GET'])
def ping():
    return jsonify({
        "status": "ok",
        "message": "pong",
        "version": "4.0.0-simple",
        "hailo_device": os.path.exists("/dev/hailo0")
    })

@app.route('/predict', methods=['POST'])
def predict():
    return jsonify({"result": "processed"})

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "service": "Immich ML - Simplified",
        "status": "running"
    })

if __name__ == '__main__':
    logger.info("🚀 Immich ML Server iniciado")
    app.run(host='0.0.0.0', port=3003)
