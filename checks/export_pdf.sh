#!/bin/bash
# Export every deck to PDF for viewing on any device: checks/export_pdf.sh
set -e
cd "$(dirname "$0")/.."
OUT=dist/pdf; rm -rf "$OUT"; mkdir -p "$OUT"
for f in dist/decks/*.pptx dist/Money_Choices_Markets_ALL_SESSIONS.pptx; do
  soffice --headless --convert-to pdf --outdir "$OUT" "$f" >/dev/null 2>&1
done
ls "$OUT"
