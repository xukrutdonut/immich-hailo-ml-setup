#!/bin/bash
# Monitor en tiempo real del servidor ML Hailo

echo "🔥 Monitoreando servidor ML Hailo en tiempo real..."
echo "Presiona Ctrl+C para detener"
echo ""

while true; do
    clear
    echo "════════════════════════════════════════════════════"
    echo "⏱️  $(date '+%Y-%m-%d %H:%M:%S')"
    echo "════════════════════════════════════════════════════"
    
    # Estadísticas ML
    echo ""
    echo "📊 ESTADÍSTICAS ML:"
    curl -s http://192.168.0.113:3003/stats 2>/dev/null | python3 -m json.tool
    
    # CPU y Memoria
    echo ""
    echo "💻 SISTEMA RPi4:"
    ssh arkantu@192.168.0.113 "
        echo 'CPU: '\$(top -bn1 | grep 'Cpu(s)' | awk '{print 100 - \$8\"%\"}')
        echo 'RAM: '\$(free -h | grep Mem | awk '{print \$3\" / \"\$2}')
    "
    
    echo ""
    echo "📝 Últimas 3 operaciones:"
    ssh arkantu@192.168.0.113 "docker logs immich-hailo-ml-unified --tail 3 2>/dev/null | grep -E 'Request #|caras|CLIP|OK'"
    
    sleep 5
done
