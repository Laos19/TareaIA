package com.tareia.app

import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.widget.RemoteViews
import com.tareia.app.quwi.RachaQuwi

/**
 * Widget de racha (2×2). Siempre es el mismo: llama, días y frase. Cambian el fondo
 * y el dibujo de Quwi según el grupo (ver GrupoRacha). Se refresca cada 30 min y al
 * completar una tarea.
 */
class QuwiWidget : AppWidgetProvider() {
    override fun onUpdate(context: Context, manager: AppWidgetManager, ids: IntArray) = pintar(context, manager, ids)

    companion object {
        fun refrescar(context: Context) {
            val manager = AppWidgetManager.getInstance(context)
            val ids = manager.getAppWidgetIds(ComponentName(context, QuwiWidget::class.java))
            if (ids.isNotEmpty()) pintar(context, manager, ids)
        }

        private fun pintar(context: Context, manager: AppWidgetManager, ids: IntArray) {
            val estado = RachaQuwi.estado(context)
            val pelaje = RachaQuwi.pelaje(context)
            val capa = RachaQuwi.accesorio(context).capa(estado.animo)
            val numero = if (estado.grupo.claro) 0xFFFF8A1F.toInt() else 0xFFFFFFFF.toInt()
            val frase = if (estado.grupo.claro) 0xFFE07A1F.toInt() else 0xEBFFFFFF.toInt()
            val abrir = PendingIntent.getActivity(
                context, 0, Intent(context, MainActivity::class.java),
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
            )
            val vista = RemoteViews(context.packageName, R.layout.widget_quwi).apply {
                setInt(R.id.widget_raiz, "setBackgroundResource", estado.grupo.fondo)
                setImageViewResource(R.id.widget_quwi, estado.animo.dibujo(pelaje))
                if (capa != null) {
                    setImageViewResource(R.id.widget_accesorio, capa)
                    setViewVisibility(R.id.widget_accesorio, android.view.View.VISIBLE)
                } else setViewVisibility(R.id.widget_accesorio, android.view.View.GONE)
                setTextViewText(R.id.widget_numero, estado.racha.toString())
                setTextColor(R.id.widget_numero, numero)
                setInt(R.id.widget_llama, "setColorFilter", numero)
                setTextViewText(R.id.widget_frase, estado.animo.frase)
                setTextColor(R.id.widget_frase, frase)
                setOnClickPendingIntent(R.id.widget_raiz, abrir)
            }
            ids.forEach { manager.updateAppWidget(it, vista) }
        }
    }
}
