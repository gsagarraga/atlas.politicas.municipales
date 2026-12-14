# Arquitectura · Atlas de Políticas Municipales

## Entrada y datos

index.html reúne React, los registros de POLICIES y los componentes. App coordina la selección y los filtros. EvidenceBadge representa la evidencia.

## Componentes y dependencias

GlobeView usa amCharts 5 y geodatos externos. Si faltan esas bibliotecas, el componente activa una vista alternativa. og-image.png es la vista previa social.

## Verificación de extremo a extremo

Combiná dos filtros, probá una búsqueda sin resultados y restablecé la selección. Comprobá que el catálogo siga accesible si falla el globo.


## Pruebas de la actualización

Si amCharts no está disponible, usá la alternativa de tarjetas. Probá una consulta, abrí una ficha y cerrala con Escape. Verificá que se mantengan el filtro y el foco. Comprobá por separado los enlaces externos.

Desde la raíz, ejecutá `python tests/verificar.py` con Python 3. El control usa la biblioteca estándar y lee los archivos locales.

[Volver al proyecto](README.md)
