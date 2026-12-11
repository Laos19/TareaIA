# Speech: demo de QuwiNotes (5–6 min)

> Tener la app abierta en el celular y la sesión iniciada. Las acotaciones entre corchetes son lo que se hace en pantalla.

## 1. Apertura (30 s)

Buenos días. Les presentamos **QuwiNotes**, antes TARE·IA.

Todos aquí hemos tenido una entrega que se nos pasó porque estaba enterrada en el aula virtual, en un PDF del sílabo o en un mensaje del grupo. QuwiNotes junta todas esas fechas en un solo lugar, las ordena y te dice qué hacer primero.

Y no lo hace solo: lo acompaña **Quwi**, nuestro cuy. [Mostrar a Quwi en Inicio.]

## 2. Quwi (40 s)

Quwi es un cuy, un animal muy nuestro. Lo dibujamos nosotros: blanco, con orejas de nube y una mancha de color sobre el ojo.

Cada estudiante lo personaliza: basta mantener presionado a Quwi. [Mantener presionado.] Elijo el pelaje, naranja o turquesa, y un accesorio: lentes redondos, lentes cuadrados, corbata, casco, audífonos o auriculares. El accesorio se adapta al ánimo: si Quwi se tapa los ojos o se queda a oscuras, los lentes desaparecen, y si se derrite, el casco baja con él. El mismo Quwi aparece en el widget de la pantalla de inicio.

Quwi cambia según cómo vas. [Tocar a Quwi varias veces para pasar por sus emociones.] Si ya estudiaste, celebra. Si se hace tarde y no has avanzado, se pone nervioso. Y si estás por perder la racha, se derrite. La idea es la misma que usa Duolingo: que te dé un poco de pena dejarlo solo.

## 3. Inicio (40 s)

[Pantalla Inicio.] Al abrir la app ves lo urgente: qué vence hoy, qué vence esta semana y cuántas tareas te faltan validar.

Arriba está Quwi con tu racha: los días seguidos en que completaste algo. El mensaje cambia según la hora y según si tu racha peligra.

Lo mismo sale en el **widget** de la pantalla de inicio del celular. Es un solo widget, pero el dibujo cambia durante el día: en la mañana Quwi te invita a repasar y en la noche, si no avanzaste, te ruega. [Mostrar el widget en el escritorio del celular.]

## 4. Aula virtual (60 s)

[Ir a Integraciones.] Lo más útil: QuwiNotes se conecta con el **aula virtual de la UPT**.

Moodle permite exportar el calendario con un enlace privado. Lo pegamos una sola vez y la app trae las entregas. La sincronización corre al abrir la app si pasaron tres horas o más, y también cuando tocas «Sincronizar ahora». [Tocar «Sincronizar ahora».]

Si el profesor mueve una fecha, la app la actualiza y no la duplica. El enlace se guarda cifrado en el celular, con el Keystore de Android, porque funciona como una contraseña.

Lo probamos en un Redmi Note 14 real.

## 5. Tareas y validación (45 s)

[Ir a Tareas.] Cada tarea pasa por estados: **por validar, pendiente, en progreso y entregada**.

Lo que llega del aula o lo que detecta la IA entra como «por validar». Nada se da por hecho sin que tú lo confirmes. [Validar una tarea.] Así evitamos que la app invente fechas.

## 6. Importar (30 s)

[Ir a Importar.] Si el profesor manda un sílabo o una foto de la pizarra, lo importas y la app saca las actividades con sus fechas. También entran como «por validar».

## 7. Plan con IA (60 s)

[Ir a Plan → proponer plan.] Aquí la IA arma tu semana. Le enviamos tus tareas, sus fechas y su prioridad a Gemini, y nos devuelve bloques de estudio por día.

Dos cosas importantes:
- Si la IA falla o no hay internet, la app arma el plan con un algoritmo local por prioridad. El plan nunca se queda vacío.
- La propuesta es un borrador: no toca tus tareas hasta que la confirmas.

[Confirmar plan.] Y cuando completas una tarea, suma un día a tu racha. Quwi y el widget lo notan al instante. [Completar una tarea y volver a Inicio.]

## 8. Lo demás (30 s)

[Mostrar «Más».] Además tienes horario de clases, calendario, apuntes por curso, papelera, recordatorios con notificaciones y un reporte en PDF de tu avance. También se puede sincronizar con Google Calendar.

## 9. Por detrás (40 s)

[Opcional, en la laptop.] Por detrás hay una API en Fastify con PostgreSQL. La base de datos está versionada con Liquibase y la infraestructura se levanta con Terraform. Hay un dashboard web con métricas de uso.

Cada cambio pasa por GitHub Actions: pruebas unitarias, de mutación, de integración y de interfaz, además de análisis con SonarCloud, Semgrep y Snyk.

En el código usamos patrones de diseño donde resolvían algo concreto:
- **State** para el ciclo de vida de las tareas.
- **Strategy** para cambiar entre el plan con IA y el plan local.
- **Prototype** para que el plan sea un borrador.
- **Builder**, **Abstract Factory**, **Repository** y **Facade** en el resto.

## 10. Cierre (20 s)

QuwiNotes no te hace la tarea, pero sí se asegura de que no se te pase ninguna.

Y si se te pasa, Quwi se va a enterar. [Mostrar a Quwi derretido o el widget.] Gracias.

---

### Si preguntan

- **¿Y si Moodle cambia el calendario?** La app actualiza la fecha de la tarea que ya existe, no crea otra.
- **¿Y si la IA se equivoca?** Todo lo que viene de la IA entra como «por validar», y el plan es un borrador hasta que lo confirmas.
- **¿Dónde se guardan los datos?** En el celular, con Room. El enlace del aula va cifrado con el Keystore. La API solo recibe métricas de uso.
- **¿Por qué un cuy?** Porque es peruano y es tierno. Y queríamos un personaje propio, no uno genérico.
