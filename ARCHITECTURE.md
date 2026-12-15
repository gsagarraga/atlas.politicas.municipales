# Arquitectura · Atlas de Políticas Municipales

## Entrada y datos

index.html reúne React, los registros de POLICIES y los componentes. App coordina la selección y los filtros. EvidenceBadge representa la evidencia.

## Componentes y dependencias

GlobeView usa las copias de amCharts 5 y worldHigh de lib/globo/. Conservá el enlace de atribución y la licencia. Se pueden usar tarjetas si no se carga la biblioteca. Si faltan esas bibliotecas, el componente activa una vista alternativa. og-image.png es la vista previa social.

## Verificación de extremo a extremo

Combiná dos filtros, probá una búsqueda sin resultados y restablecé la selección. Comprobá que el catálogo siga accesible si falla el globo.


## Pruebas de la actualización

Si amCharts no está disponible, usá la alternativa de tarjetas. Probá una consulta, abrí una ficha y cerrala con Escape. Verificá que se mantengan el filtro y el foco. Comprobá por separado los enlaces externos.

Desde la raíz, ejecutá `python tests/verificar.py` con Python 3. El control usa la biblioteca estándar y lee los archivos locales.

[Volver al proyecto](README.md)

## Atrás en celulares

Las páginas con paneles usan entradas temporales de historial. Los selectores de la lista layers se ordenan desde el fondo hasta la ventana superior. El código de cierre reutiliza los controles de la interfaz. Al agregar una ventana, verificá Atrás, cierre manual y regreso a la página anterior.

Probá la portada sin conexiones externas. Deben verse los puntos y el globo incluso sin Animated.js. Actualizá los archivos del motor y del mapa en conjunto.

## Control de publicación

Ejecutá `python3 tests/sitio.py` antes de integrar cambios. Verifica metadatos, dependencias locales, sintaxis JavaScript y los controles de datos disponibles. Si cambia la interfaz, renová `docs/vista.webp` desde la portada pública y revisá el teclado y el ancho móvil.
