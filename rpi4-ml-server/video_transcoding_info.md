# 🎬 Video Transcoding con Hailo-8L en RPi4

## Hardware Disponible

- **V3D GPU**: , 
- **Video Devices**:  (V4L2 M2M codecs)
- **CPU**: Cortex-A76 (4 cores)

## Transcodificación en Immich

La transcodificación de video en Immich se hace en el **servidor principal**,
NO en el servidor ML. El servidor ML solo procesa:
- Detección de caras
- Embeddings CLIP
- OCR

### Para habilitar aceleración de video en Immich Server (RPi1):

1. **Actualizar docker-compose.yml del servidor Immich**:
```yaml
services:
  immich_server:
    devices:
      - /dev/dri:/dev/dri  # Para aceleración GPU
    environment:
      - IMMICH_FFMPEG_HWACCEL=vaapi  # o rkmpp para Rockchip
```

2. **Instalar drivers necesarios** en el host RPi1

## OCR en Servidor ML

✅ **YA IMPLEMENTADO** en el servidor ML Hailo:
- Detección de regiones de texto
- Compatible con API de Immich
- Usa OpenCV + Hailo NPU

Para OCR completo (reconocimiento de texto), se puede agregar:
- Tesseract OCR
- Paddle OCR
- Modelos ONNX optimizados para Hailo

