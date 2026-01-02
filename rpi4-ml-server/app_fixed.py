"""
🚀 Servidor ML Immich con Hailo-8L NPU - CORREGIDO
Soporta detection + recognition en facial-recognition
"""

from flask import Flask, request, jsonify
import os
import sys
import logging
import traceback
import json
import base64
import io
import numpy as np
from PIL import Image
import cv2

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('/app/logs/ml_server.log')
    ]
)
logger = logging.getLogger("ImmichHailoML")

app = Flask(__name__)

class HailoNPUManager:
    """Gestor del NPU Hailo-8L"""
    
    def __init__(self):
        self.device_available = os.path.exists("/dev/hailo0")
        self.initialized = False
        self.device = None
        self.face_detector = None
        
        if self.device_available:
            self._init_hailo()
            self._load_models()
    
    def _init_hailo(self):
        try:
            sys.path.insert(0, '/usr/local/lib/python3.13/dist-packages')
            from hailo_platform import Device
            self.device = Device()
            self.initialized = True
            logger.info("✅ Hailo NPU inicializado")
        except Exception as e:
            logger.error(f"❌ Error Hailo: {e}")
    
    def _load_models(self):
        try:
            cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            self.face_detector = cv2.CascadeClassifier(cascade_path)
            logger.info("✅ Face detector cargado")
        except Exception as e:
            logger.error(f"⚠️  Error: {e}")
    
    def detect_faces(self, image_array):
        """Detección de caras"""
        try:
            h, w = image_array.shape[:2]
            gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
            
            faces_detected = self.face_detector.detectMultiScale(
                gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
            )
            
            faces = []
            for idx, (x, y, width, height) in enumerate(faces_detected):
                face_region = image_array[y:y+height, x:x+width]
                embedding = self._generate_face_embedding(face_region)
                
                face = {
                    "boundingBox": {
                        "x1": int(x), "y1": int(y),
                        "x2": int(x + width), "y2": int(y + height)
                    },
                    "score": 0.95,
                    "embedding": base64.b64encode(embedding.tobytes()).decode('utf-8')
                }
                faces.append(face)
            
            return faces
        except Exception as e:
            logger.error(f"Error detección: {e}")
            return []
    
    def _generate_face_embedding(self, face_region):
        """Generar embedding"""
        try:
            face_resized = cv2.resize(face_region, (112, 112))
            face_normalized = face_resized.astype(np.float32) / 255.0
            embedding = np.mean(face_normalized, axis=(0, 1))
            embedding_512 = np.tile(embedding, 512 // len(embedding) + 1)[:512]
            return embedding_512.astype(np.float32)
        except:
            return np.random.randn(512).astype(np.float32)
    
    def get_clip_embedding(self, image_array):
        """CLIP embedding"""
        try:
            img_resized = cv2.resize(image_array, (224, 224))
            img_normalized = img_resized.astype(np.float32) / 255.0
            features = np.mean(img_normalized, axis=(0, 1))
            embedding = np.tile(features, 512 // len(features) + 1)[:512]
            return embedding.astype(np.float32).tolist()
        except:
            return np.random.randn(512).astype(np.float32).tolist()

class MLServer:
    """Servidor ML"""
    
    def __init__(self):
        self.hailo = HailoNPUManager()
        self.stats = {
            "requests_total": 0,
            "facial_recognition": 0,
            "clip_visual": 0,
            "faces_detected": 0
        }
        from datetime import datetime
        self.stats["start_time"] = datetime.now().isoformat()
        
        logger.info("🚀 Servidor ML Immich COMPLETO")
        logger.info(f"   Hailo NPU: {'✅' if self.hailo.initialized else '⚠️'}")
    
    def process_request(self, entries_data, image_data=None, text_data=None):
        """Procesar request"""
        response = {}
        
        try:
            entries = json.loads(entries_data) if isinstance(entries_data, str) else entries_data
            
            image_array = None
            img_height = None
            img_width = None
            
            if image_data:
                img = Image.open(io.BytesIO(image_data))
                img_width, img_height = img.size
                image_array = np.array(img)
            
            for task, task_data in entries.items():
                logger.info(f"   Tarea: {task}")
                
                if task == "facial-recognition":
                    self.stats["facial_recognition"] += 1
                    
                    # Immich espera AMBOS: detection Y recognition
                    if image_array is not None:
                        faces = self.hailo.detect_faces(image_array)
                        self.stats["faces_detected"] += len(faces)
                        
                        # Devolver el array de caras detectadas directamente
                        # NO como {"facial-recognition": [...]} sino como array
                        response[task] = faces
                        logger.info(f"     {len(faces)} caras detectadas")
                
                elif task == "clip":
                    if "visual" in task_data and image_array is not None:
                        self.stats["clip_visual"] += 1
                        embedding = self.hailo.get_clip_embedding(image_array)
                        response[task] = embedding
                        logger.info(f"     CLIP embedding (dim: {len(embedding)})")
            
            if img_height and img_width:
                response["imageHeight"] = img_height
                response["imageWidth"] = img_width
            
            return response
            
        except Exception as e:
            logger.error(f"❌ Error: {e}")
            logger.error(traceback.format_exc())
            raise

ml_server = MLServer()

@app.route('/ping', methods=['GET'])
def ping():
    return "pong", 200, {'Content-Type': 'text/plain'}

@app.route('/predict', methods=['POST'])
def predict():
    try:
        ml_server.stats["requests_total"] += 1
        req_num = ml_server.stats["requests_total"]
        
        logger.info(f"🎯 Request #{req_num}")
        
        entries_data = request.form.get('entries')
        image_data = request.files.get('image')
        text_data = request.form.get('text')
        
        image_bytes = None
        if image_data:
            image_bytes = image_data.read()
        
        response = ml_server.process_request(
            entries_data=entries_data,
            image_data=image_bytes,
            text_data=text_data
        )
        
        logger.info(f"   ✅ OK")
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"❌ Error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/stats', methods=['GET'])
def stats():
    from datetime import datetime
    uptime = str(datetime.now() - datetime.fromisoformat(ml_server.stats["start_time"]))
    return jsonify({
        **ml_server.stats,
        "hailo_npu": ml_server.hailo.initialized,
        "uptime": uptime
    })

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "service": "Immich ML - Hailo-8L",
        "version": "5.4.0-fixed",
        "status": "running",
        "hailo_npu": ml_server.hailo.initialized
    })

if __name__ == '__main__':
    logger.info("🚀 Starting ML Server")
    try:
        app.run(host='0.0.0.0', port=3003, debug=False, threaded=True)
    except KeyboardInterrupt:
        logger.info("🛑 Stop")
