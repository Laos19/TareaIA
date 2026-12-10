package com.tareia.app.quwi

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import java.time.LocalDate
import java.time.LocalDateTime

class SelectorQuwiTest {
    private val hoy = LocalDate.of(2026, 12, 10)

    @Test fun racha_cuenta_dias_seguidos_hasta_hoy() {
        assertEquals(3, SelectorQuwi.racha(setOf(hoy, hoy.minusDays(1), hoy.minusDays(2), hoy.minusDays(4)), hoy))
    }

    @Test fun racha_sigue_viva_si_hoy_aun_no_estudia() {
        assertEquals(2, SelectorQuwi.racha(setOf(hoy.minusDays(1), hoy.minusDays(2)), hoy))
    }

    @Test fun racha_se_pierde_si_falto_ayer() {
        assertEquals(0, SelectorQuwi.racha(setOf(hoy.minusDays(2)), hoy))
    }

    @Test fun grupo_segun_estudio_y_hora() {
        assertEquals(GrupoRacha.YaEstudio, SelectorQuwi.grupo(true, 5, 23))
        assertEquals(GrupoRacha.Perdida, SelectorQuwi.grupo(false, 0, 9))
        assertEquals(GrupoRacha.Manana, SelectorQuwi.grupo(false, 5, 9))
        assertEquals(GrupoRacha.Tarde, SelectorQuwi.grupo(false, 5, 15))
        assertEquals(GrupoRacha.Peligra, SelectorQuwi.grupo(false, 5, 20))
        assertEquals(GrupoRacha.UltimaHora, SelectorQuwi.grupo(false, 5, 23))
    }

    @Test fun el_animo_siempre_pertenece_a_su_grupo() {
        val dias = setOf(hoy.minusDays(1))
        for (h in 0..23) {
            val e = SelectorQuwi.estado(dias, LocalDateTime.of(hoy, java.time.LocalTime.of(h, 0)))
            assertTrue(e.animo in e.grupo.animos)
        }
    }

    @Test fun cada_animo_esta_en_un_solo_grupo() {
        AnimoQuwi.entries.forEach { a -> assertEquals(1, GrupoRacha.entries.count { a in it.animos }) }
    }
}

class AccesorioQuwiTest {
    @Test fun en_la_oscuridad_no_hay_accesorio() {
        AccesorioQuwi.entries.forEach { assertEquals(null, it.capa(AnimoQuwi.OjosRojos)) }
    }

    @Test fun lentes_no_van_sobre_lentes_de_sol() {
        assertEquals(null, AccesorioQuwi.Lentes.capa(AnimoQuwi.Relax))
        assertTrue(AccesorioQuwi.Corbata.capa(AnimoQuwi.Relax) != null)
    }

    @Test fun casco_no_va_sobre_audifonos_ni_vincha() {
        assertEquals(null, AccesorioQuwi.Casco.capa(AnimoQuwi.Musica))
        assertEquals(null, AccesorioQuwi.Casco.capa(AnimoQuwi.Vincha))
    }

    @Test fun derretido_usa_la_capa_desplazada_y_sin_corbata() {
        assertEquals(com.tareia.app.R.drawable.quwi_acc_lentes_derretido, AccesorioQuwi.Lentes.capa(AnimoQuwi.Derretido))
        assertEquals(null, AccesorioQuwi.Corbata.capa(AnimoQuwi.Derretido))
    }

    @Test fun sin_accesorio_nunca_dibuja_capa() {
        AnimoQuwi.entries.forEach { assertEquals(null, AccesorioQuwi.Ninguno.capa(it)) }
    }
}
