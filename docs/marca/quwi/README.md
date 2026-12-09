# Quwi, la mascota de QuwiNotes

Quwi es un cuy abisinio con lentes que le quedan grandes, pegados con cinta en el puente.

| Rasgo | Por qué |
|---|---|
| Remolino en la coronilla | Es el pelo en espiral de los cuyes abisinios. Hace que se reconozca la silueta y el ícono. |
| Lentes con montura tomate y cinta | Es lo único con color fuerte, así que la vista va ahí primero. Además son el chiste del personaje. |
| Dos dientes | Los incisivos del cuy. |
| Lápiz mordido | Sale cuando Quwi está trabajando con tus tareas. |
| Forma de pera, sin cola | Cabeza angosta y base ancha: los lentes sobresalen del contorno. |

## Expresiones

| Archivo | Cuándo aparece |
|---|---|
| `svg/quwi-hola.svg` | Al abrir la app y en la configuración inicial |
| `svg/quwi-concentrado.svg` | Mientras la IA arma el plan semanal |
| `svg/quwi-popcorn.svg` | Al marcar una entrega como hecha |
| `svg/quwi-preocupado.svg` | Cuando una entrega vence en menos de 24 h |
| `svg/quwi-dormido.svg` | Cuando no hay nada pendiente |
| `svg/quwi-wheek.svg` | Cuando el aula virtual trae una tarea nueva |

`svg/quwi-perfil.svg` y `svg/quwi-espalda.svg` completan las vistas del personaje.

## Colores

Pelaje `#F8C592` · Canela `#E9975C` · Franja `#FFFCF6` · Montura `#EE6B55` · Cinta `#F4E6B8` · Lápiz `#FFD25E` · Patitas `#FFB4A6` · Tinta `#3B2620`

## Regenerar

Todos los SVG salen de `generar_quwi.py`. El trazo "a mano" no es un filtro: los puntos se desplazan con una semilla fija, así que cada ejecución da exactamente el mismo dibujo.

```python
from generar_quwi import front, svg
open("quwi-hola.svg", "w").write(svg(front("hola")))
```
