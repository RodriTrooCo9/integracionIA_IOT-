#!/usr/bin/env bash
# ==============================================================================
# Script de Respaldo Automatizado del Sistema IoT Invernadero Papa
# Proyecto de Tesis - La Paz, Bolivia
# Respalda: Base SQLite, Configuraciones Docker, Dashboards y Datos InfluxDB
# ==============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE_DIR="${BASE_DIR:-$(cd "${SCRIPT_DIR}/.." && pwd)}"
BACKUP_DIR="${BACKUP_DIR:-${BASE_DIR}/backups}"
INCLUDE_SECRETS="${INCLUDE_SECRETS:-0}"
RETENTION_DAYS="${RETENTION_DAYS:-7}"

if [ -n "${PYTHON_BIN:-}" ]; then
    PYTHON_CMD="${PYTHON_BIN}"
elif [ -x "${BASE_DIR}/.venv/bin/python" ]; then
    PYTHON_CMD="${BASE_DIR}/.venv/bin/python"
else
    PYTHON_CMD="python3"
fi

TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_NAME="backup_invernadero_${TIMESTAMP}"
DEST_TAR="${BACKUP_DIR}/${BACKUP_NAME}.tar.gz"
TEMP_DIR=$(mktemp -d /tmp/backup_iot_XXXXXX)
trap 'rm -rf "${TEMP_DIR}"' EXIT

echo "======================================================================"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] Iniciando respaldo automatizado IoT..."
echo "BASE_DIR=${BASE_DIR} | INCLUDE_SECRETS=${INCLUDE_SECRETS}"
echo "======================================================================"

mkdir -p "${BACKUP_DIR}"
mkdir -p "${TEMP_DIR}/data"
mkdir -p "${TEMP_DIR}/config"

# 1. Respaldo consistente de Base de Datos SQLite (WAL Flush)
DB_SRC="${BASE_DIR}/data/invernadero_relacional.db"
if [ -f "${DB_SRC}" ]; then
    echo "• Respaldando base de datos relacional SQLite (API nativa WAL)..."
    "${PYTHON_CMD}" -c "import sqlite3, sys; s = sqlite3.connect(sys.argv[1]); d = sqlite3.connect(sys.argv[2]); s.backup(d); d.close(); s.close()" \
        "${DB_SRC}" "${TEMP_DIR}/data/invernadero_relacional.db"
fi

# 2. Respaldo de Archivos de Configuración (y secretos solo si INCLUDE_SECRETS=1)
echo "• Respaldando configuraciones (Mosquitto, Telegraf, Grafana, Docker)..."
if [ -d "${BASE_DIR}/config" ]; then
    cp -r "${BASE_DIR}/config" "${TEMP_DIR}/"
fi
if [ -f "${BASE_DIR}/docker-compose.yml" ]; then
    cp "${BASE_DIR}/docker-compose.yml" "${TEMP_DIR}/"
fi

ENV_INCLUDED="false"
if [ "${INCLUDE_SECRETS}" = "1" ]; then
    if [ -f "${BASE_DIR}/.env" ]; then
        cp "${BASE_DIR}/.env" "${TEMP_DIR}/.env"
        chmod 600 "${TEMP_DIR}/.env"
        ENV_INCLUDED="true"
        echo "  [WARN] .env incluido en el respaldo (INCLUDE_SECRETS=1)."
    fi
else
    rm -f "${TEMP_DIR}/.env"
    echo "  [INFO] .env excluido por seguridad (INCLUDE_SECRETS=0)."
fi

# 3. Exportar metadatos del estado del sistema
cat <<EOF > "${TEMP_DIR}/metadata.json"
{
  "timestamp": "${TIMESTAMP}",
  "proyecto": "Tesis IoT-PID-IA Invernadero Papa La Paz",
  "include_secrets": $( [ "${INCLUDE_SECRETS}" = "1" ] && echo "true" || echo "false" ),
  "env_incluido": ${ENV_INCLUDED},
  "archivos_incluidos": [
    "data/invernadero_relacional.db",
    "config/mosquitto",
    "config/telegraf",
    "config/grafana",
    "docker-compose.yml"
  ]
}
EOF

# 4. Comprimir archivo tar.gz
echo "• Comprimiendo archivo de respaldo..."
tar -czf "${DEST_TAR}" -C "${TEMP_DIR}" .
if [ "${INCLUDE_SECRETS}" = "1" ]; then
    chmod 600 "${DEST_TAR}"
fi

BACKUP_SIZE=$(du -h "${DEST_TAR}" | cut -f1)
echo "✔ Respaldo completado con éxito: ${DEST_TAR} (${BACKUP_SIZE})"

# 5. Política de Retención: Eliminar respaldos con más de RETENTION_DAYS días
echo "• Aplicando política de retención (conservar últimos ${RETENTION_DAYS} días)..."
find "${BACKUP_DIR}" -type f -name "backup_invernadero_*.tar.gz" -mtime +"${RETENTION_DAYS}" -delete

echo "======================================================================"
echo "Instalación en Crontab recomendada (ejecución diaria a las 02:00 AM):"
echo "0 2 * * * /bin/bash ${BASE_DIR}/scripts/backup_sistema_iot.sh >> ${BACKUP_DIR}/backup.log 2>&1"
echo "======================================================================"
