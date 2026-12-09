# Quwi v4: diseño de Adriana, entintado

Esta versión reemplaza a la v3. Parte del boceto de Adriana: cuy blanco, orejas de nube, mancha de color sobre el ojo derecho y babero triangular.

- `laminas/`: el personaje, la personalización, las emociones, el widget y las pantallas de carga.
- `svg/`: 17 emociones en naranja (con lentes redondos) y en turquesa (sin accesorios), más los seis accesorios.
- `generar_quwi.py` y `emociones.py`: con estos dos archivos se regeneran todos los SVG.

## Widget de racha

Hay un solo widget. La app elige un grupo según si el estudiante ya estudió hoy y la hora. Dentro del grupo sale una imagen al azar.

| Grupo | Cuándo | Emociones |
|---|---|---|
| A | Ya completó un bloque del plan de hoy | celebra, musica, relax, on_fire |
| B | No ha estudiado, antes de las 12:00 | feliz, listo, vincha |
| C | De 12:00 a 18:00 | aburrido, asomado |
| D | De 18:00 a 22:00 | suplica, sudando, llorando, derretido |
| E | De 22:00 a 23:59 | enojado, ojos_rojos |
| F | Racha en 0 | dormido, solito |
