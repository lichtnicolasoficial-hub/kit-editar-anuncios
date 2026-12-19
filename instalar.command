#!/bin/bash
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then
  python3 instalar.py
else
  echo "Falta Python 3. Instálalo desde https://www.python.org/downloads/ y vuelve a abrir este archivo."
fi
read -p "Presiona Enter para cerrar"
