# Contexto para Claude · Atlas de Políticas Municipales

Catálogo de políticas públicas locales que permite explorar experiencias internacionales, su temática y la evidencia disponible.

En un proyecto de Claude Chat, consultá [AGENTS.md](AGENTS.md), [ARCHITECTURE.md](ARCHITECTURE.md) y [CHANGELOG.md](CHANGELOG.md) junto con los archivos de la tarea. Si faltan cambios recientes, comprobá qué rama y archivos se sincronizaron.

Conservá los identificadores de las fichas. Distinguí resultados medidos de objetivos declarados y mantené el vínculo entre afirmación, fuente y nivel de evidencia.

Cuando propongas cambios desde el chat, distinguí el código sugerido de los cambios ya guardados en GitHub. Las tareas de [TODO.md](TODO.md) son propuestas.

## Control de publicación

Ejecutá `python3 tests/sitio.py` antes de integrar cambios. Verifica metadatos, dependencias locales, sintaxis JavaScript y los controles de datos disponibles. Si cambia la interfaz, renová `docs/vista.webp` desde la portada pública y revisá el teclado y el ancho móvil.
