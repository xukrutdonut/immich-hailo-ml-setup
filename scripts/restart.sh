#!/bin/bash
# Reiniciar servicios Immich y ML

echo "🔄 Reiniciando servicios..."
echo ""

echo "1️⃣ Reiniciando servidor ML (RPi4)..."
ssh arkantu@192.168.0.113 "cd ~/docker/immich-hailo-ml-unified && docker compose restart"
echo "✅ ML Server reiniciado"

echo ""
echo "2️⃣ Reiniciando Immich Server (RPi1)..."
ssh arkantu@192.168.0.193 "docker restart immich_server"
echo "✅ Immich Server reiniciado"

echo ""
echo "⏳ Esperando 30 segundos para que inicien..."
sleep 30

echo ""
echo "3️⃣ Verificando estado..."
echo ""
echo "Ping ML Server:"
curl -s http://192.168.0.113:3003/ping
echo ""

echo ""
echo "✅ Servicios reiniciados correctamente"
