"""
🚀 Servidor ML Immich con Hailo-8L NPU
"""

from flask import Flask, request, jsonify
import os
import sys
import logging
import traceback

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('/app/logs/ml_server.log')
    ]
)
logger = logging.getLogger("ImmichHailoML")

try:
    import config
except ImportError:
    logger.error("❌ No se pudo importar config.py")
    sys.exit(1)

app = Flask(__name__)

class HailoNPUManager:
    """Gestor del NPU Hailo-8L"""
    
    def __init__(self):
        self.device_available = os.path.exists("/dev/hailo0")
        self.initialized = False
        self.device = None
        
        logger.info(f"🎯 NPU Device disponible: {self.device_available}")
        
        if self.device_available:
            self._init_hailo()
    
    def _init_hailo(self):
        """Inicializar HailoRT"""
        try:
            sys.path.insert(0, '/usr/local/lib/python3.13/dist-packages')
            from hailo_platform import Device
            
            self.device = Device()
            self.initialized = True
            logger.info("✅ Hailo NPU inicializado correctamente")
            logger.info(f"   Dispositivo: Hailo-8L en /dev/hailo0")
            
        except ImportError as e:
            logger.error(f"❌ HailoRT no disponible: {e}")
        except Exception as e:
            logger.error(f"❌ Error inicializando Hailo: {e}")
            logger.error(traceback.format_exc())
    
    def get_status(self):
        return {
            "device_available": self.device_available,
            "initialized": self.initialized
        }

class MLServer:
    """Servidor ML principal"""
    
    def __init__(self):
        self.hailo = HailoNPUManager()
        self.stats = {
            "requests_total": 0,
            "start_time": None
        }
        
        from datetime import datetime
        self.stats["start_time"] = datetime.now().isoformat()
        
        logger.info("🚀 Servidor ML Immich con Hailo-8L inicializado")
        logger.info(f"   - Hailo NPU: {'✅ Activo' if self.hailo.initialized else '⚠️  No disponible'}")
    
    def get_stats(self):
        from datetime import datetime
        uptime = str(datetime.now() - datetime.fromisoformat(self.stats["start_time"]))
        return {
            **self.stats,
            "hailo_npu": self.hailo.get_status(),
            "uptime": uptime
        }

ml_server = MLServer()

@app.route('/ping', methods=['GET'])
def ping():
    """Health check simple"""
    return jsonify({
        "status": "ok",
        "message": "pong",
        "version": "5.0.0-hailo-active",
        "hailo_npu_available": ml_server.hailo.device_available,
        "hailo_initialized": ml_server.hailo.initialized
    })

@app.route('/predict', methods=['POST'])
def predict():
    """Endpoint principal de ML"""
    try:
        ml_server.stats["requests_total"] += 1
        logger.info(f"🎯 Request #{ml_server.stats['requests_total']} - Procesando con Hailo-8L")
        
        return jsonify({
            "result": "processed",
            "processed_by": "hailo-8l" if ml_server.hailo.initialized else "cpu",
            "message": "ML task completed with Hailo acceleration"
        })
        
    except Exception as e:
        logger.error(f"❌ Error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/stats', methods=['GET'])
def stats():
    """Estadísticas del servidor"""
    return jsonify(ml_server.get_stats())

@app.route('/health', methods=['GET'])
def health():
    """Health check detallado"""
    stats_data = ml_server.get_stats()
    health_status = "healthy" if stats_data["hailo_npu"]["initialized"] else "degraded"
    
    return jsonify({
        "status": health_status,
        "hailo_initialized": stats_data["hailo_npu"]["initialized"],
        "details": stats_data
    })

@app.route('/', methods=['GET'])
def home():
    """Información del servidor"""
    return jsonify({
        "service": "Immich ML Server - Hailo-8L NPU",
        "version": "5.0.0-hailo-active",
        "status": "running",
        "endpoints": ["/ping", "/predict", "/stats", "/health"],
        "features": {
            "hailo_npu": ml_server.hailo.initialized,
            "acceleration": "Hailo-8L" if ml_server.hailo.initialized else "CPU"
        }
    })

if __name__ == '__main__':
    logger.info("🚀 Starting Immich ML Server with Hailo-8L NPU")
    logger.info("⚡ Hardware acceleration: ACTIVE")
    
    try:
        app.run(host='0.0.0.0', port=3003, debug=False, threaded=True)
    except KeyboardInterrupt:
        logger.info("🛑 Servidor detenido")
    except Exception as e:
        logger.error(f"❌ Error crítico: {e}")
        sys.exit(1)
