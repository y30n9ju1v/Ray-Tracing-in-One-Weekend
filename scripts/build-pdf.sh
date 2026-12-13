#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
TMP_DIR="/tmp/rtow_pdf_build"
TMP_HTML="${TMP_DIR}/index.html"
OUT_PDF="${ROOT_DIR}/RayTracingInOneWeekend.pdf"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

mkdir -p "${TMP_DIR}/fonts"

# Locate locally installed KoPubWorld Dotum Pro fonts (user or system font dir)
FONT_SRC=""
for d in "${HOME}/Library/Fonts" "/Library/Fonts"; do
  if [ -f "${d}/KoPubWorld Dotum_Pro Medium.otf" ]; then
    FONT_SRC="${d}"
    break
  fi
done

if [ -n "${FONT_SRC}" ]; then
  cp -f "${FONT_SRC}/KoPubWorld Dotum_Pro Light.otf" "${TMP_DIR}/fonts/KoPubWorldDotumPL.otf" 2>/dev/null || true
  cp -f "${FONT_SRC}/KoPubWorld Dotum_Pro Medium.otf" "${TMP_DIR}/fonts/KoPubWorldDotumPM.otf" 2>/dev/null || true
  cp -f "${FONT_SRC}/KoPubWorld Dotum_Pro Bold.otf" "${TMP_DIR}/fonts/KoPubWorldDotumPB.otf" 2>/dev/null || true
fi

asciidoctor \
  --failure-level=WARN \
  -a toc=auto \
  -a "imagesdir=${ROOT_DIR}/images" \
  -o "${TMP_HTML}" \
  "${ROOT_DIR}/index.adoc"

# Inject relative @font-face URLs so headless Chrome embeds KoPubWorld Dotum Pro reliably
if [ -f "${TMP_DIR}/fonts/KoPubWorldDotumPM.otf" ]; then
  python3 -c '
p = "/tmp/rtow_pdf_build/index.html"
html = open(p).read()
css = """<style>
@font-face { font-family: "KoPubDotumBook"; src: url("fonts/KoPubWorldDotumPL.otf") format("opentype"); font-weight: 300; font-style: normal; }
@font-face { font-family: "KoPubDotumBook"; src: url("fonts/KoPubWorldDotumPM.otf") format("opentype"); font-weight: 400; font-style: normal; }
@font-face { font-family: "KoPubDotumBook"; src: url("fonts/KoPubWorldDotumPM.otf") format("opentype"); font-weight: 500; font-style: normal; }
@font-face { font-family: "KoPubDotumBook"; src: url("fonts/KoPubWorldDotumPB.otf") format("opentype"); font-weight: 700; font-style: normal; }
</style>
"""
html = html.replace("</head>", css + "</head>", 1)
open(p, "w").write(html)
'
fi

"${CHROME}" \
  --headless=new \
  --disable-gpu \
  --no-pdf-header-footer \
  --virtual-time-budget=20000 \
  --print-to-pdf="${OUT_PDF}" \
  "file://${TMP_HTML}"

echo "Built ${OUT_PDF}"
