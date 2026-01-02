#!/bin/bash
# Backup de configuraciones

BACKUP_DIR=~/immich-backups/$(date +%Y%m%d_%H%M%S)
mkdir -p $BACKUP_DIR

echo "💾 Creando backup en: $BACKUP_DIR"
echo ""

echo "1️⃣ Backup RPi4 (ML Server)..."
ssh arkantu@192.168.0.113 "cd ~/docker/immich-hailo-ml-unified && tar czf /tmp/ml-server-backup.tar.gz *.py *.yml *.md config.py"
scp arkantu@192.168.0.113:/tmp/ml-server-backup.tar.gz $BACKUP_DIR/
echo "✅ ML Server respaldado"

echo ""
echo "2️⃣ Backup RPi1 (Immich Server)..."
ssh arkantu@192.168.0.193 "cd /mnt/raid0/docker-cfg/immich && tar czf /tmp/immich-config-backup.tar.gz docker-compose.yml .env"
scp arkantu@192.168.0.193:/tmp/immich-config-backup.tar.gz $BACKUP_DIR/
echo "✅ Immich Server respaldado"

echo ""
echo "✅ Backup completado en: $BACKUP_DIR"
ls -lh $BACKUP_DIR/
