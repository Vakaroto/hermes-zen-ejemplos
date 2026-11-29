# Hermes Agent, parte 2 · comandos del módulo práctico

Cambia `usuario@servidor` por los tuyos. Nunca pegues claves en un chat.

## Dónde entrar
| Puerta | Cómo se entra |
|---|---|
| Terminal del servidor | ssh usuario@servidor |
| Chat en la terminal | hermes |
| Panel web | http://127.0.0.1:9119 (con túnel) |
| App de escritorio | Settings → Gateways → SSH |
| Telegram | hermes gateway setup |
| Configuración | carpeta ~/.hermes/ |

## Entrar al servidor y al panel

1 · Entrar al servidor
```
ssh usuario@servidor
```

2 · En el servidor: ¿corre el panel?
```
hermes dashboard --status
```

3 · En tu computadora: abrir el túnel
```
ssh -L 9119:127.0.0.1:9119 usuario@servidor
```

4 · En tu navegador
```
http://127.0.0.1:9119
```

## Comprobar que funciona

Versión
```
hermes --version
```

Diagnóstico
```
hermes doctor
```

Mensajería
```
hermes gateway status
```

Una sola pregunta
```
hermes -z "¿Qué hora es?"
```

## Modelo y respaldo

Elegir modelo
```
hermes model
```

Cuenta de ChatGPT, sin navegador
```
hermes auth add openai-codex --no-browser
```

Agregar respaldo
```
hermes fallback add
```

Ver y comprobar
```
hermes fallback list
hermes fallback check
```

## Dónde está cada cosa

Dentro de ~/.hermes/
```
config.yaml        configuración
```

Secretos: se editan con nano, no en el chat
```
.env               claves
```

Instrucciones
```
skills/            habilidades
```

Lo que recuerda
```
memories/          memoria
```

Cómo contesta
```
SOUL.md            personalidad
```

## Tu primera habilidad: SKILL.md

skills/mias/estado-disco/SKILL.md
```
---
name: estado-disco
description: Dice cuánto disco libre tiene este equipo.
  Úsala cuando pregunten por el espacio o el disco.
---
```

Qué ejecutar
```
# Estado del disco
python3 ~/.hermes/skills/mias/estado-disco/scripts/disco.py
```

Reglas
```
- Solo lectura: nunca borres archivos.
- Contesta en una frase. Si pasa de 85 %, avisa.
```

## El programa: disco.py

scripts/disco.py
```
#!/usr/bin/env python3
import shutil
total, usado, libre = shutil.disk_usage("/")
```

Imprimir el resultado
```
print(f"Libre: {libre / 1e9:.0f} GB de {total / 1e9:.0f} GB "
      f"({usado / total:.0%} usado)")
```

## Instalar y probar

Copiar la habilidad
```
mkdir -p ~/.hermes/skills/mias
cp -r estado-disco ~/.hermes/skills/mias/
```

Probar el programa
```
python3 ~/.hermes/skills/mias/estado-disco/scripts/disco.py
```

Verificar que aparece
```
hermes skills list --source local
```

Preguntarle al agente
```
hermes -z "¿Cuánto disco me queda?"
```

## Servicios, registros y conexiones

Estado del servicio
```
systemctl --user status hermes-gateway.service
```

Reiniciar tras un cambio
```
systemctl --user restart hermes-gateway.service
```

Últimos registros
```
journalctl --user -u hermes-gateway.service -n 50
```

Conectar Notion
```
hermes mcp install notion
hermes mcp list
```

## Perfil de prueba y tareas programadas

Perfil aparte
```
hermes profile create curso --clone
hermes -p curso skills list
```

Tarea diaria a las 8:00
```
hermes cron create "0 8 * * *" \
  "Resume el estado del equipo" --name "Resumen diario"
```

El ejemplo completo está en la carpeta `habilidades/estado-disco/`.
