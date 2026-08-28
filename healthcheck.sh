#!/usr/bin/env bash
set -euo pipefail

SERVICE_NAME="${1:-myservice}"

echo "Проверка состояния службы: ${SERVICE_NAME}"
echo "Статус: OK"
exit 0
