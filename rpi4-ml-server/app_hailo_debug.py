"""Servidor ML Immich con logging detallado"""
from flask import Flask, request, jsonify
import os, sys, logging, traceback, json

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("ImmichHailoML")

app = Flask(__name__)

class HailoNPUManager:
    def __init__(self):
        self.device_available = os.path.exists("/dev/hailo0")
        self.initialized = False
        self.device = None
        
        if self.device_available:
            self._init_hailo()
    
    def _init_hailo(self):
        try:
            sys.path.insert(0, '/usr/local/lib/python3.13/dist-packages')
            from hailo_platform import Device
            self.device = Device()
            self.initialized = True
            logger.info("✅ Hailo NPU inicializado")
        except Exception as e:
            logger.error(f"❌ Error Hailo: {e}")

class MLServer:
    def __init__(self):
        self.hailo = HailoNPUManager()
        self.stats = {"requests_total": 0}
        logger.info(f"🚀 ML Server - Hailo NPU: {'✅ Activo' if self.hailo.initialized else '⚠️  No disponible'}")

ml_server = MLServer()

@app.route('/ping', methods=['GET'])
def ping():
    return jsonify({"status": "ok", "message": "pong", "hailo_initialized": ml_server.hailo.initialized})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        ml_server.stats["requests_total"] += 1
        req_num = ml_server.stats["requests_total"]
        
        # Capturar y registrar el request completo
        data = request.get_json()
        logger.info(f"🎯 Request #{req_num} - Data: {json.dumps(data, indent=2) if data else 'No JSON'}")
        
        # Guardar el primer request completo en archivo
        if req_num == 1:
            with open('/app/logs/first_request.json', 'w') as f:
                json.dump({
                    'data': data,
                    'headers': dict(request.headers),
                    'method': request.method,
                    'path': request.path
                }, f, indent=2)
        
        return jsonify({
            "result": "processed",
            "processed_by": "hailo-8l" if ml_server.hailo.initialized else "cpu"
        })
        
    except Exception as e:
        logger.error(f"❌ Error: {e}")
        logger.error(traceback.format_exc())
        return jsonify({"error": str(e)}), 500

@app.route('/stats', methods=['GET'])
def stats():
    return jsonify(ml_server.stats)

@app.route('/', methods=['GET'])
def home():
    return jsonify({"service": "Immich ML Server - Debug", "status": "running"})

if __name__ == '__main__':
    logger.info("🚀 Starting debug ML Server")
    app.run(host='0.0.0.0', port=3003, debug=False, threaded=True)
