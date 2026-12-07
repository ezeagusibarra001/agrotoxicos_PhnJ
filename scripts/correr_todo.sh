#!/usr/bin/env bash
# correr_todo.sh — Corre el pipeline completo en orden.
#
# Requiere haber corrido antes:  bash scripts/00_instalar_herramientas.sh
#
# Uso:  bash scripts/correr_todo.sh
#
# Cada paso usa lo que dejó el anterior, así que el orden no es opcional.
# Si un paso falla, el script se detiene ahí (no tiene sentido seguir con
# datos incompletos).
#
# Tiempos aproximados en una Mac M-series:
#   01 descarga de datos .................. ~5 min (depende de la red)
#   02 búsqueda de homólogos .............. ~1 min
#   03 residuos catalíticos ............... ~1 min
#   04 modelado y calidad ................. ~15 min (minimización con OpenMM)
#   05 docking ............................ ~10 min (12 receptores x 5 semillas)
#   06 figuras estructurales .............. ~1 min

set -euo pipefail
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RAIZ"

PY="./.venv/bin/python"
if [ ! -x "$PY" ]; then
  echo "No hay entorno virtual. Corré primero:"
  echo "  bash scripts/00_instalar_herramientas.sh"
  exit 1
fi

for paso in 01_descargar_datos 02_buscar_homologos 03_residuos_cataliticos \
            04_modelado_calidad 05_docking_glifosato 06_figuras_estructurales; do
  echo
  echo "################################################################"
  echo "# $paso"
  echo "################################################################"
  if [ "$paso" = "05_docking_glifosato" ]; then
    "$PY" "scripts/${paso}.py" --semillas 5
  else
    "$PY" "scripts/${paso}.py"
  fi
done

echo
echo "Pipeline completo. Resultados en results/ y figures/."
