---
name: estado-disco
description: Dice cuánto disco libre tiene este equipo. Úsala cuando pregunten por el espacio o el disco.
---
# Estado del disco

Ejecuta:

    python3 ~/.hermes/skills/mias/estado-disco/scripts/disco.py

Reglas:
- Es solo lectura: nunca borres archivos para liberar espacio.
- Contesta en una frase. Si el uso pasa de 85 %, avisa.
