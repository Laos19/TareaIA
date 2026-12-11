package com.tareia.app.quwi

import android.content.Context
import com.tareia.app.R
import java.time.LocalDate
import java.time.LocalDateTime

/** Pelaje elegido por el estudiante. Naranja lleva los lentes redondos del diseño original. */
enum class Pelaje { Naranja, Turquesa }

/**
 * Grupo del widget de racha. La app mira si el estudiante ya estudió hoy y la hora,
 * escoge el grupo y dentro del grupo rota la imagen (cambia cada hora).
 */
enum class GrupoRacha(
    val inicio: Long, val fin: Long, val fondo: Int, val claro: Boolean, val animos: List<AnimoQuwi>,
) {
    YaEstudio(0xFFEFFCF3, 0xFFCFF3DD, R.drawable.widget_fondo_a, true,
        listOf(AnimoQuwi.Celebra, AnimoQuwi.Musica, AnimoQuwi.Relax, AnimoQuwi.OnFire)),
    Manana(0xFF33D9C9, 0xFF1BB3D6, R.drawable.widget_fondo_b, false,
        listOf(AnimoQuwi.Feliz, AnimoQuwi.Listo, AnimoQuwi.Vincha)),
    Tarde(0xFF7E70F6, 0xFF9A55EE, R.drawable.widget_fondo_c, false,
        listOf(AnimoQuwi.Aburrido, AnimoQuwi.Asomado)),
    Peligra(0xFFFFA23F, 0xFFFF7428, R.drawable.widget_fondo_d, false,
        listOf(AnimoQuwi.Suplica, AnimoQuwi.Sudando, AnimoQuwi.Llorando, AnimoQuwi.Derretido)),
    UltimaHora(0xFFB8242F, 0xFF741322, R.drawable.widget_fondo_e, false,
        listOf(AnimoQuwi.Enojado, AnimoQuwi.OjosRojos)),
    Perdida(0xFF20307A, 0xFF0D1540, R.drawable.widget_fondo_f, false,
        listOf(AnimoQuwi.Dormido, AnimoQuwi.Solito));

    companion object {
        fun de(animo: AnimoQuwi): GrupoRacha = entries.first { animo in it.animos }
    }
}

data class EstadoQuwi(val racha: Int, val grupo: GrupoRacha, val animo: AnimoQuwi)

/** Reglas puras (sin Android) para poder probarlas en JVM. */
object SelectorQuwi {
    fun grupo(estudioHoy: Boolean, racha: Int, hora: Int): GrupoRacha = when {
        estudioHoy -> GrupoRacha.YaEstudio
        racha == 0 -> GrupoRacha.Perdida
        hora < 12 -> GrupoRacha.Manana
        hora < 18 -> GrupoRacha.Tarde
        hora < 22 -> GrupoRacha.Peligra
        else -> GrupoRacha.UltimaHora
    }

    /** Días seguidos estudiados que terminan hoy o ayer (si hoy aún no estudia, la racha sigue viva). */
    fun racha(dias: Set<LocalDate>, hoy: LocalDate): Int {
        var dia = if (hoy in dias) hoy else hoy.minusDays(1)
        var n = 0
        while (dia in dias) { n++; dia = dia.minusDays(1) }
        return n
    }

    fun estado(dias: Set<LocalDate>, ahora: LocalDateTime): EstadoQuwi {
        val hoy = ahora.toLocalDate()
        val racha = racha(dias, hoy)
        val g = grupo(hoy in dias, racha, ahora.hour)
        val giro = (hoy.dayOfYear * 24 + ahora.hour) % g.animos.size
        return EstadoQuwi(racha, g, g.animos[giro])
    }
}

/** Guarda los días en que el estudiante completó algo y el pelaje elegido. */
object RachaQuwi {
    private const val PREFS = "quwi"
    private fun prefs(c: Context) = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE)

    fun dias(c: Context): Set<LocalDate> =
        prefs(c).getStringSet("dias", emptySet()).orEmpty().mapNotNull { runCatching { LocalDate.parse(it) }.getOrNull() }.toSet()

    fun registrarHoy(c: Context) {
        val dias = prefs(c).getStringSet("dias", emptySet()).orEmpty().toMutableSet()
        // Solo hacen falta los últimos días para calcular la racha; se guardan 400.
        dias += LocalDate.now().toString()
        prefs(c).edit().putStringSet("dias", dias.sorted().takeLast(400).toSet()).apply()
    }

    fun estado(c: Context): EstadoQuwi = SelectorQuwi.estado(dias(c), LocalDateTime.now())

    fun pelaje(c: Context): Pelaje = runCatching { Pelaje.valueOf(prefs(c).getString("pelaje", null) ?: "") }.getOrDefault(Pelaje.Naranja)

    fun cambiarPelaje(c: Context, p: Pelaje) = prefs(c).edit().putString("pelaje", p.name).apply()

    /** Por defecto, los lentes redondos del diseño original. */
    fun accesorio(c: Context): AccesorioQuwi =
        runCatching { AccesorioQuwi.valueOf(prefs(c).getString("accesorio", null) ?: "") }.getOrDefault(AccesorioQuwi.Lentes)

    fun cambiarAccesorio(c: Context, a: AccesorioQuwi) = prefs(c).edit().putString("accesorio", a.name).apply()
}
