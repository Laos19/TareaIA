# Changelog

## [3.0.1](https://github.com/Laos19/TareaIA/compare/v3.0.0...v3.0.1) (2026-12-11)


### 📚 Documentación

* **pages:** portada como QuwiNotes con telemetría, entrega de la Unidad III y videos ([930925d](https://github.com/Laos19/TareaIA/commit/930925d2c9b29976b0cadbb9b148527d33add2a8))
* **pages:** portada QuwiNotes con telemetría y entrega de la Unidad III ([bdf5f75](https://github.com/Laos19/TareaIA/commit/bdf5f75f5eef98918494f95fcff971d8776eaf4f))
* **presentacion:** diapositivas de QuwiNotes 3.0.0 ([bd2d475](https://github.com/Laos19/TareaIA/commit/bd2d4751b9dfa37c3c6df685833dc97822e7d60e))
* **presentacion:** diapositivas de QuwiNotes 3.0.0 para la Unidad III ([13e5570](https://github.com/Laos19/TareaIA/commit/13e55709ae6df0b93dfd986c858ec42eba682046))
* **telemetria:** reporte de utilización 2026-12-11 ([fe9e1c9](https://github.com/Laos19/TareaIA/commit/fe9e1c94715c25a6fbc4e4f51af1b3e918ef023f))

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
