#!/usr/bin/env bash
# 00_instalar_herramientas.sh — Deja el entorno listo para correr el pipeline.
#
# Instala las herramientas externas, crea el entorno virtual de Python y
# descarga el binario de AutoDock Vina. Es idempotente: se puede correr
# cuantas veces haga falta.
#
# Uso:  bash scripts/00_instalar_herramientas.sh
#
# Probado en macOS (Apple Silicon) con Homebrew. En Linux, reemplazar los
# `brew install` por el gestor de paquetes correspondiente y bajar el binario
# de Vina para Linux en lugar del de macOS.

set -u
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RAIZ" || exit 1

echo "==> 1/3  Herramientas externas (Homebrew)"
# blast      : BLASTP para la búsqueda de homólogos
# mafft      : alineamiento múltiple
# open-babel : conversión de formatos y protonación para el docking
# pymol      : figuras estructurales y sesión de la demo
for f in blast mafft open-babel pymol; do
  if brew list "$f" >/dev/null 2>&1; then
    echo "    $f ya instalado"
  else
    echo "    instalando $f..."
    brew install "$f"
  fi
done

echo "==> 2/3  Entorno virtual de Python"
# Se fija Python 3.13: OpenMM y PDBFixer todavía no publican ruedas para 3.15.
PY=""
for c in /Library/Frameworks/Python.framework/Versions/3.13/bin/python3 \
         /opt/homebrew/bin/python3.13 python3.13; do
  if command -v "$c" >/dev/null 2>&1; then PY="$c"; break; fi
done
if [ -z "$PY" ]; then
  echo "    ! no se encontró Python 3.13; instalalo con: brew install python@3.13"
  exit 1
fi
if [ ! -x .venv/bin/python ]; then
  "$PY" -m venv .venv
fi
./.venv/bin/pip install --quiet --upgrade pip
./.venv/bin/pip install --quiet -r requirements.txt
echo "    $(./.venv/bin/python -V) con las dependencias instaladas"

echo "==> 3/3  AutoDock Vina 1.2.5"
mkdir -p tools
if [ -x tools/vina ]; then
  echo "    ya está descargado"
else
  # El binario oficial para macOS es x86_64; en Apple Silicon corre con Rosetta.
  curl -sL --max-time 180 -o tools/vina \
    "https://github.com/ccsb-scripps/AutoDock-Vina/releases/download/v1.2.5/vina_1.2.5_mac_x86_64"
  chmod +x tools/vina
fi
if [ "$(uname -m)" = "arm64" ]; then
  arch -x86_64 ./tools/vina --version 2>/dev/null | head -1 \
    || echo "    ! si falla, instalá Rosetta:  softwareupdate --install-rosetta"
else
  ./tools/vina --version 2>/dev/null | head -1
fi

echo
echo "Listo. Para correr todo el análisis:  bash scripts/correr_todo.sh"
