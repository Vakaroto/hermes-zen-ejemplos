#!/usr/bin/env python3
import sys
from datetime import datetime
from pathlib import Path

ARCHIVO = Path.home() / "notas-agente.txt"

if len(sys.argv) == 3 and sys.argv[1] == "agregar" and sys.argv[2].strip():
    with ARCHIVO.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%Y-%m-%d %H:%M}  {' '.join(sys.argv[2].split())}\n")
    print("Nota guardada.")
elif len(sys.argv) == 2 and sys.argv[1] == "listar":
    print(ARCHIVO.read_text(encoding="utf-8") if ARCHIVO.exists() else "No hay notas.")
else:
    sys.exit('Uso: notas.py listar | notas.py agregar "texto"')
