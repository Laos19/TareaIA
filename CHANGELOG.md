# Changelog

## [3.0.0](https://github.com/Laos19/TareaIA/releases/tag/v3.0.0) (2026-12-11)

### ✨ Funcionalidades

* La app pasa a llamarse **QuwiNotes**, con un ícono nuevo: la cabeza de Quwi.
* Quwi, la mascota: cuy naranja o turquesa con 17 emociones. Se toca para cambiar de emoción y se mantiene presionado para personalizarlo.
* Accesorios a elegir: lentes redondos o cuadrados, corbata, casco, audífonos o auriculares. Se adaptan a la emoción.
* Un único widget de racha: la imagen de Quwi cambia con la hora y con el estado de la racha.
* Al completar una tarea se suma un día a la racha y se actualiza el widget.

### 🧪 Pruebas

* `SelectorQuwiTest` (cuenta de la racha, grupo por hora, emoción) y `AccesorioQuwiTest` (reglas de los accesorios).

### 🔁 Integración continua

* `telemetria.yml`: genera cada semana el reporte de telemetría de utilización en `docs/telemetria/`.
* El Release publica el APK como `quwinotes-android-<versión>.apk`.

### 📚 Documentación

* Entrega de la Unidad III (`docs/entrega/ENTREGA-Unidad-III.*`), guion del video y registro de los 50 videos de usuarios (`docs/evidencias/`).
* Speech de la demo (`docs/presentacion/speech-demo-quwinotes.*`) y diseño de Quwi v4 (`docs/marca/quwi/v4/`).
