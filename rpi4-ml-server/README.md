# 🚀 Immich ML Server - Hailo-8L NPU Unified

**Servidor ML unificado para Immich con soporte para NPU Hailo-8L**

## ✨ Características

- ✅ **Detección facial real** con InsightFace
- ✅ **Embeddings CLIP** (simulados, pendiente modelo real)
- ✅ **Soporte NPU Hailo-8L** (cuando HailoRT esté disponible)
- ✅ **Fallback a CPU** automático
- ✅ **Dockerizado** y fácil de desplegar
- ✅ **API compatible** con Immich ML

## 🚀 Inicio Rápido

### Construcción
```bash
./manage.sh build
```

### Iniciar servidor
```bash
./manage.sh start
```

### Ver logs
```bash
./manage.sh logs
```

### Verificar estado
```bash
./manage.sh health
```

### Pruebas completas
```bash
./manage.sh test
```

## 📊 Endpoints

- `GET /ping` - Health check simple
- `GET /health` - Health check detallado
- `GET /stats` - Estadísticas del servidor
- `POST /predict` - Endpoint principal de ML
  - Soporta detección facial
  - Soporta CLIP embeddings

## 🔧 Configuración Immich

En tu servidor Immich, configura el archivo `.env`:

```env
IMMICH_MACHINE_LEARNING_URL=http://192.168.0.113:3003
```

Luego reinicia Immich:
```bash
docker restart immich_server
```

## 📁 Estructura

```
immich-hailo-ml-unified/
├── app.py              # Servidor ML principal
├── config.py           # Configuración
├── Dockerfile          # Imagen Docker
├── docker-compose.yml  # Orquestación
├── requirements.txt    # Dependencias Python
├── manage.sh           # Script de gestión
├── logs/               # Logs del servidor
└── models/             # Modelos ML (auto-descargados)
```

## 🔍 Troubleshooting

### Ver logs en tiempo real
```bash
./manage.sh logs
```

### Reconstruir imagen
```bash
./manage.sh rebuild
```

### Verificar Hailo NPU
```bash
ls -la /dev/hailo0
hailortcli fw-control identify
```

## 📝 Notas

- **InsightFace** descarga modelos automáticamente en el primer uso (~500MB)
- Los modelos se guardan en `./models/` para persistencia
- El servidor funciona en CPU si Hailo NPU no está disponible
- Compatible con Immich v2.x

## 🏆 Estado

- ✅ Servidor funcionando
- ✅ Detección facial operativa (InsightFace)
- ⚠️  CLIP embeddings simulados (pendiente modelo real)
- ⚠️  HailoRT SDK pendiente de configuración
- ⚠️  Modelos HEF pendientes

## 📄 Licencia

MIT
