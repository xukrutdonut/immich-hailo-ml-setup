
case "$1" in
    build)
        echo "🔨 Building Immich Hailo ML Unified image..."
        docker compose build --no-cache
        ;;
    start)
        echo "🚀 Starting Immich Hailo ML Unified server..."
        docker compose up -d
        sleep 8
        echo "📊 Status:"
        docker compose ps
        echo ""
        echo "🔍 Testing endpoint:"
        curl -s http://localhost:3003/ping | python3 -m json.tool 2>/dev/null || curl -s http://localhost:3003/ping
        ;;
    stop)
        echo "⏹️  Stopping Immich Hailo ML server..."
        docker compose down
        ;;
    restart)
        echo "🔄 Restarting Immich Hailo ML server..."
        docker compose restart
        sleep 5
        curl -s http://localhost:3003/ping | python3 -m json.tool 2>/dev/null
        ;;
    logs)
        echo "📜 Viewing logs..."
        docker compose logs -f immich-hailo-ml-unified
        ;;
    stats)
        echo "📊 Server statistics:"
        curl -s http://localhost:3003/stats | python3 -m json.tool 2>/dev/null || curl -s http://localhost:3003/stats
        ;;
    health)
        echo "🏥 Health check:"
        curl -s http://localhost:3003/health | python3 -m json.tool 2>/dev/null || curl -s http://localhost:3003/health
        ;;
    test)
        echo "🧪 Testing ML endpoints..."
        echo ""
        echo "📡 1. Ping test:"
        curl -s http://localhost:3003/ping | python3 -m json.tool 2>/dev/null
        echo ""
        echo "🏥 2. Health check:"
        curl -s http://localhost:3003/health | python3 -m json.tool 2>/dev/null
        echo ""
        echo "📊 3. Stats:"
        curl -s http://localhost:3003/stats | python3 -m json.tool 2>/dev/null
        ;;
    rebuild)
        echo "🔄 Rebuild and restart..."
        docker compose down
        docker compose build --no-cache
        docker compose up -d
        sleep 8
        curl -s http://localhost:3003/health | python3 -m json.tool 2>/dev/null
        ;;
    *)
        echo "🐋 Immich Hailo ML Unified - Docker Management"
        echo "============================================="
        echo "Usage: $0 {build|start|stop|restart|logs|stats|health|test|rebuild}"
        echo ""
        echo "Commands:"
        echo "  build    - Build Docker image"
        echo "  start    - Start ML server container"
        echo "  stop     - Stop ML server container"
        echo "  restart  - Restart ML server container"
        echo "  logs     - View container logs (follow mode)"
        echo "  stats    - Show server statistics"
        echo "  health   - Show health status"
        echo "  test     - Test all endpoints"
        echo "  rebuild  - Rebuild image and restart"
        exit 1
        ;;
esac
