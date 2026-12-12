#!/usr/bin/env bash
# Copia el contenido de la carpeta de archivos del proyecto (donde trabajan los hilos de Claude)
# a este repo, y deja listo el commit. Uso: herramientas/sincronizar.sh [carpeta-origen]
set -euo pipefail
ORIGEN="${1:-/mnt/project-files}"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
for d in juegos dados-de-taberna; do
  rm -rf "$REPO/$d.tmp" && cp -r "$ORIGEN/$d" "$REPO/$d.tmp"
  # conservar archivos propios del repo
  [ -f "$REPO/$d/_estilo/fuentes/LICENCIAS.md" ] && cp "$REPO/$d/_estilo/fuentes/LICENCIAS.md" "$REPO/$d.tmp/_estilo/fuentes/" 2>/dev/null || true
  rm -rf "$REPO/$d" && mv "$REPO/$d.tmp" "$REPO/$d"
done
find "$REPO" -name __pycache__ -prune -exec rm -rf {} +
cd "$REPO" && git add -A && git status --short
echo "Revisá los cambios y hacé: git commit -m '...' && git push"
