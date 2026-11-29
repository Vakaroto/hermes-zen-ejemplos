# Ejemplos del curso Hermes Agent, parte 2 (ZEN por dentro)

| Carpeta | Qué enseña |
|---|---|
| habilidades/estado-disco | consulta de solo lectura |
| habilidades/notas | escribir con confirmación |
| habilidades/estado-web | consultar una dirección con un argumento |
| plantillas | modo local (sin probar) y nombres de claves |
| COMANDOS.md | comandos del módulo práctico |

## Instalar (Linux o Mac)
Abre una terminal dentro de esta carpeta:

    mkdir -p ~/.hermes/skills/mias
    cp -r habilidades/estado-disco habilidades/notas habilidades/estado-web ~/.hermes/skills/mias/
    hermes skills list --source local

Abre una conversación nueva y pregunta, por ejemplo:
- ¿Cuánto disco me queda?
- Anota que mañana reviso los respaldos.
- ¿Responde https://ejemplo.com?

## Antes de usar
Lee cada archivo antes de instalarlo. Las reglas de una habilidad son instrucciones para el modelo, no una barrera técnica.
Si usas un perfil de Hermes distinto del principal, copia las habilidades en la carpeta skills de ese perfil.
