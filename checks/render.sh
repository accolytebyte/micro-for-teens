#!/bin/bash
# Render each session deck to PNGs for visual review: checks/render.sh [deck-glob]
set -e
cd "$(dirname "$0")/.."
OUT=dist/render; mkdir -p "$OUT"
for f in dist/decks/${1:-*}.pptx; do
  soffice --headless --convert-to pdf --outdir "$OUT" "$f" >/dev/null 2>&1
  b=$(basename "$f" .pptx)
  pdftoppm -r 40 -png "$OUT/$b.pdf" "$OUT/$b"
done
echo "rendered to $OUT"
