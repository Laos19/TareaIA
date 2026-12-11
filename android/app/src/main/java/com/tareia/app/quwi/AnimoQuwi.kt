package com.tareia.app.quwi

import com.tareia.app.R

/**
 * Las 17 emociones de Quwi: frase y dibujo base en cada pelaje (sin el accesorio del estudiante).
 * [usaCabeza]: la emoción ya trae algo en la cabeza (vincha, audífonos).
 * [tapaOjos]: la emoción tapa los ojos (lentes de sol, ojos rojos).
 * [enOscuridad]: solo se ven los ojos; no se dibuja ningún accesorio.
 * [derretido]: la cabeza está más abajo; los accesorios usan su versión desplazada.
 */
enum class AnimoQuwi(
    val frase: String, val naranja: Int, val turquesa: Int,
    val usaCabeza: Boolean, val tapaOjos: Boolean, val enOscuridad: Boolean, val derretido: Boolean,
) {
    Feliz("¿Repasamos?", R.drawable.quwi_naranja_feliz, R.drawable.quwi_turquesa_feliz, false, false, false, false),
    Listo("¿Listo para estudiar?", R.drawable.quwi_naranja_listo, R.drawable.quwi_turquesa_listo, false, false, false, false),
    Vincha("¡Tú puedes!", R.drawable.quwi_naranja_vincha, R.drawable.quwi_turquesa_vincha, true, false, false, false),
    Aburrido("¿Una tarea rapidita?", R.drawable.quwi_naranja_aburrido, R.drawable.quwi_turquesa_aburrido, false, false, false, false),
    Asomado("¿Tienes 5 minutos?", R.drawable.quwi_naranja_asomado, R.drawable.quwi_turquesa_asomado, false, false, false, false),
    Suplica("Porfa, ¿estudiamos?", R.drawable.quwi_naranja_suplica, R.drawable.quwi_turquesa_suplica, false, false, false, false),
    Sudando("¡No la dejes romperse!", R.drawable.quwi_naranja_sudando, R.drawable.quwi_turquesa_sudando, false, false, false, false),
    Llorando("Se está haciendo tarde", R.drawable.quwi_naranja_llorando, R.drawable.quwi_turquesa_llorando, false, false, false, false),
    Derretido("¡Salva tu racha!", R.drawable.quwi_naranja_derretido, R.drawable.quwi_turquesa_derretido, false, false, false, true),
    Enojado("¡Última oportunidad!", R.drawable.quwi_naranja_enojado, R.drawable.quwi_turquesa_enojado, false, false, false, false),
    OjosRojos("Quedan pocas horas", R.drawable.quwi_naranja_ojos_rojos, R.drawable.quwi_turquesa_ojos_rojos, false, true, true, false),
    Dormido("Hora de volver", R.drawable.quwi_naranja_dormido, R.drawable.quwi_turquesa_dormido, false, false, false, false),
    Solito("Te extrañamos", R.drawable.quwi_naranja_solito, R.drawable.quwi_turquesa_solito, false, false, false, false),
    Celebra("¡Bien hecho!", R.drawable.quwi_naranja_celebra, R.drawable.quwi_turquesa_celebra, false, false, false, false),
    Musica("¡Vas volando!", R.drawable.quwi_naranja_musica, R.drawable.quwi_turquesa_musica, true, false, false, false),
    Relax("Racha a salvo", R.drawable.quwi_naranja_relax, R.drawable.quwi_turquesa_relax, false, true, false, false),
    OnFire("¡Estás que ardes!", R.drawable.quwi_naranja_on_fire, R.drawable.quwi_turquesa_on_fire, false, false, false, false);

    fun dibujo(pelaje: Pelaje): Int = if (pelaje == Pelaje.Turquesa) turquesa else naranja
}

/** Accesorios que el estudiante elige. Se dibujan como una capa encima de la emoción. */
enum class AccesorioQuwi(val etiqueta: String, private val capa: Int?, private val capaDerretido: Int?, private val va: Zona) {
    Ninguno("Sin accesorio", null, null, Zona.Nada),
    Lentes("Lentes redondos", R.drawable.quwi_acc_lentes, R.drawable.quwi_acc_lentes_derretido, Zona.Ojos),
    LentesCuadrados("Lentes cuadrados", R.drawable.quwi_acc_lentes_cuadrados, R.drawable.quwi_acc_lentes_cuadrados_derretido, Zona.Ojos),
    Corbata("Corbata", R.drawable.quwi_acc_corbata, null, Zona.Cuerpo),
    Casco("Casco", R.drawable.quwi_acc_casco, R.drawable.quwi_acc_casco_derretido, Zona.Cabeza),
    Audifonos("Audífonos", R.drawable.quwi_acc_audifonos, R.drawable.quwi_acc_audifonos_derretido, Zona.Cabeza),
    Auriculares("Auriculares y celular", R.drawable.quwi_acc_auriculares, R.drawable.quwi_acc_auriculares_derretido, Zona.Cabeza);

    enum class Zona { Nada, Ojos, Cabeza, Cuerpo }

    /** Capa a dibujar sobre [animo], o null si no corresponde (choca con lo que ya trae la emoción). */
    fun capa(animo: AnimoQuwi): Int? = when {
        animo.enOscuridad -> null
        va == Zona.Ojos && animo.tapaOjos -> null
        va == Zona.Cabeza && animo.usaCabeza -> null
        animo.derretido -> capaDerretido
        else -> capa
    }
}
