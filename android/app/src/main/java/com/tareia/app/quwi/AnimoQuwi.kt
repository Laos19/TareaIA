package com.tareia.app.quwi

import com.tareia.app.R

/** Las 17 emociones de Quwi. Cada una trae su frase y su dibujo en los dos pelajes. */
enum class AnimoQuwi(val frase: String, val naranja: Int, val turquesa: Int) {
    Feliz("¿Repasamos?", R.drawable.quwi_naranja_feliz, R.drawable.quwi_turquesa_feliz),
    Listo("¿Listo para estudiar?", R.drawable.quwi_naranja_listo, R.drawable.quwi_turquesa_listo),
    Vincha("¡Tú puedes!", R.drawable.quwi_naranja_vincha, R.drawable.quwi_turquesa_vincha),
    Aburrido("¿Una tarea rapidita?", R.drawable.quwi_naranja_aburrido, R.drawable.quwi_turquesa_aburrido),
    Asomado("¿Tienes 5 minutos?", R.drawable.quwi_naranja_asomado, R.drawable.quwi_turquesa_asomado),
    Suplica("Porfa, ¿estudiamos?", R.drawable.quwi_naranja_suplica, R.drawable.quwi_turquesa_suplica),
    Sudando("¡No la dejes romperse!", R.drawable.quwi_naranja_sudando, R.drawable.quwi_turquesa_sudando),
    Llorando("Se está haciendo tarde", R.drawable.quwi_naranja_llorando, R.drawable.quwi_turquesa_llorando),
    Derretido("¡Salva tu racha!", R.drawable.quwi_naranja_derretido, R.drawable.quwi_turquesa_derretido),
    Enojado("¡Última oportunidad!", R.drawable.quwi_naranja_enojado, R.drawable.quwi_turquesa_enojado),
    OjosRojos("Quedan pocas horas", R.drawable.quwi_naranja_ojos_rojos, R.drawable.quwi_turquesa_ojos_rojos),
    Dormido("Hora de volver", R.drawable.quwi_naranja_dormido, R.drawable.quwi_turquesa_dormido),
    Solito("Te extrañamos", R.drawable.quwi_naranja_solito, R.drawable.quwi_turquesa_solito),
    Celebra("¡Bien hecho!", R.drawable.quwi_naranja_celebra, R.drawable.quwi_turquesa_celebra),
    Musica("¡Vas volando!", R.drawable.quwi_naranja_musica, R.drawable.quwi_turquesa_musica),
    Relax("Racha a salvo", R.drawable.quwi_naranja_relax, R.drawable.quwi_turquesa_relax),
    OnFire("¡Estás que ardes!", R.drawable.quwi_naranja_on_fire, R.drawable.quwi_turquesa_on_fire);

    fun dibujo(pelaje: Pelaje): Int = if (pelaje == Pelaje.Turquesa) turquesa else naranja
}
