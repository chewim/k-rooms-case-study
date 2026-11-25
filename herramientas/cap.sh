#!/bin/bash
# Uso: herramientas/cap.sh nombre ruta [espera_ms]  →  herramientas/caps/nombre.png (1170×2532, móvil a 3x)
# Necesita la carpeta herramientas/ servida en http://localhost:8800 (ver README).
D="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$D/caps"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=3 --window-size=520,860 --virtual-time-budget=${3:-12000} --screenshot="$D/caps/raw-$1.png" "http://localhost:8800/_cap.html#$2" 2>/dev/null
sips -c 2532 1170 "$D/caps/raw-$1.png" --out "$D/caps/$1.png" >/dev/null && rm "$D/caps/raw-$1.png"
