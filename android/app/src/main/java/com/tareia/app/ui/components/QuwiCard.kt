package com.tareia.app.ui.components

import androidx.compose.foundation.ExperimentalFoundationApi
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.combinedClickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ColorFilter
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.tareia.app.QuwiWidget
import com.tareia.app.R
import com.tareia.app.quwi.AccesorioQuwi
import com.tareia.app.quwi.AnimoQuwi
import com.tareia.app.quwi.GrupoRacha
import com.tareia.app.quwi.Pelaje
import com.tareia.app.quwi.RachaQuwi

/** Dibujo de Quwi: emoción base + capa del accesorio, del mismo tamaño. */
@Composable
internal fun QuwiDibujo(animo: AnimoQuwi, pelaje: Pelaje, accesorio: AccesorioQuwi, modifier: Modifier = Modifier) {
    Box(modifier) {
        Image(painterResource(animo.dibujo(pelaje)), null, Modifier.matchParentSize())
        accesorio.capa(animo)?.let { Image(painterResource(it), null, Modifier.matchParentSize()) }
    }
}

/**
 * Quwi en Inicio: el mismo contenido que el widget de racha.
 * Toque: pasa a la siguiente emoción (útil para mostrarlas todas).
 * Toque largo: abre la personalización (pelaje y accesorio).
 */
@OptIn(ExperimentalFoundationApi::class)
@Composable
internal fun QuwiCard(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    val estado = remember { RachaQuwi.estado(context) }
    var pelaje by remember { mutableStateOf(RachaQuwi.pelaje(context)) }
    var accesorio by remember { mutableStateOf(RachaQuwi.accesorio(context)) }
    var animo by remember { mutableStateOf(estado.animo) }
    var personalizando by remember { mutableStateOf(false) }
    val grupo = GrupoRacha.de(animo)
    val numero = if (grupo.claro) Color(0xFFFF8A1F) else Color.White
    val texto = if (grupo.claro) Color(0xFF9A5A1A) else Color.White.copy(alpha = 0.9f)
    val racha = if (grupo == GrupoRacha.Perdida) 0 else estado.racha
    Box(
        modifier
            .fillMaxWidth()
            .height(150.dp)
            .clip(RoundedCornerShape(28.dp))
            .background(Brush.linearGradient(listOf(Color(grupo.inicio), Color(grupo.fin))))
            .semantics { contentDescription = "Quwi: ${animo.frase}. Racha de $racha días. Mantén presionado para personalizarlo." }
            .combinedClickable(
                onClick = { animo = AnimoQuwi.entries[(animo.ordinal + 1) % AnimoQuwi.entries.size] },
                onLongClick = { personalizando = true },
            ),
    ) {
        Column(Modifier.padding(start = 20.dp, top = 18.dp, end = 150.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                Image(painterResource(R.drawable.ic_racha), null, Modifier.size(18.dp, 24.dp), colorFilter = ColorFilter.tint(numero))
                Text("$racha", color = numero, fontSize = 30.sp, fontWeight = FontWeight.Black)
                Text(if (racha == 1) "día" else "días", color = numero, fontSize = 16.sp, fontWeight = FontWeight.Bold)
            }
            Text(animo.frase, color = texto, fontSize = 18.sp, fontWeight = FontWeight.ExtraBold)
            Text("Completa una tarea para sumar a tu racha.", color = texto, fontSize = 13.sp)
        }
        QuwiDibujo(animo, pelaje, accesorio, Modifier.align(Alignment.BottomEnd).size(150.dp, 172.dp).offset(x = 6.dp, y = 30.dp))
    }
    if (personalizando) {
        PersonalizarQuwi(
            pelaje, accesorio,
            onCambio = { p, a ->
                pelaje = p; accesorio = a
                RachaQuwi.cambiarPelaje(context, p); RachaQuwi.cambiarAccesorio(context, a)
                QuwiWidget.refrescar(context)
            },
            onCerrar = { personalizando = false },
        )
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun PersonalizarQuwi(pelaje: Pelaje, accesorio: AccesorioQuwi, onCambio: (Pelaje, AccesorioQuwi) -> Unit, onCerrar: () -> Unit) {
    AlertDialog(
        onDismissRequest = onCerrar,
        confirmButton = { TextButton(onCerrar) { Text("Listo") } },
        title = { Text("Personaliza a Quwi") },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                QuwiDibujo(AnimoQuwi.Feliz, pelaje, accesorio, Modifier.size(140.dp, 160.dp).align(Alignment.CenterHorizontally))
                Text("Pelaje", fontWeight = FontWeight.Bold)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Pelaje.entries.forEach { p -> FilterChip(p == pelaje, { onCambio(p, accesorio) }, label = { Text(p.name) }) }
                }
                Text("Accesorio", fontWeight = FontWeight.Bold)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    AccesorioQuwi.entries.forEach { a -> FilterChip(a == accesorio, { onCambio(pelaje, a) }, label = { Text(a.etiqueta) }) }
                }
            }
        },
    )
}
