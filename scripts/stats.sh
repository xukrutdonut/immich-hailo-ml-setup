#!/bin/bash
# Obtener estadísticas del servidor ML

curl -s http://192.168.0.113:3003/stats 2>/dev/null | python3 << 'EOPYTHON'
import json
import sys
from datetime import datetime

try:
    stats = json.load(sys.stdin)
    
    print("📊 ESTADÍSTICAS DEL SERVIDOR ML")
    print("=" * 50)
    print(f"Total Requests:      {stats['requests_total']:,}")
    print(f"CLIP Embeddings:     {stats['clip_visual']:,}")
    print(f"Caras Detectadas:    {stats['faces_detected']:,}")
    print(f"Face Recognition:    {stats['facial_recognition']:,}")
    print(f"Hailo NPU:           {'✅ Activo' if stats['hailo_npu'] else '❌ Inactivo'}")
    print(f"Uptime:              {stats['uptime']}")
    print("=" * 50)
    
    # Calcular velocidad
    uptime_str = stats['uptime']
    parts = uptime_str.split(':')
    hours = int(parts[0])
    minutes = int(parts[1])
    seconds = float(parts[2])
    total_seconds = hours * 3600 + minutes * 60 + seconds
    
    if total_seconds > 0:
        rate = stats['requests_total'] / total_seconds
        print(f"\n⚡ VELOCIDAD")
        print(f"Requests/segundo:    {rate:.2f}")
        print(f"Requests/minuto:     {rate * 60:.0f}")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
EOPYTHON
