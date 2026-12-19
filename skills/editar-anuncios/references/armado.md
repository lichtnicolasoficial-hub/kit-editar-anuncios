# Cómo se arma un anuncio en CapCut

Las herramientas están en `<EDICIONES>\herramientas\` y las instala la skill **editar-videos** (kit público: `kit-editar-videos-ia`). Si en `nosotros.md` hay una plantilla de armado rápido, esa va primero y esto queda de respaldo.

## La carpeta de la ronda
- Una carpeta por ronda: `<EDICIONES>\anuncios-<MMDD>\`. La siguiente empieza como **copia** de la anterior, con su lista de canciones usadas.
- **Nunca se arma ni se prueba dentro de la carpeta de una ronda entregada.** Sus proyectos leen la voz de ahí.
- Una sola pasada a la vez por carpeta. Dos a la vez dañan la vista previa, y la medida de picos sale falsa.
- Si hay varias sesiones trabajando, cada una usa archivos con el número de su anuncio.

## Paso a paso
1. **Transcribir** todos los clips: `preparar_clips.py <carpeta> <clips…>`.
2. **Tramos** en `config.json`: de la primera palabra real a la última, con la última toma buena de cada frase. `pausa_max` 0,35 con cámara apoyada y 0,8 en la mano. Sin `entrada` en `estilo_subs`, escala 1,0 y `SUBS_MAX_ANCHO=0.52`.
3. **Plan:** `plan_edit.py` → `verify_cut.py` → `repeats_to_exclusions.py` → `plan_edit.py`. Lee las exclusiones: también quitan repeticiones que van a propósito. Varios clips se planean aparte y se juntan con `unir_planes.py`.
4. **Texto corregido:** las mismas palabras del plan, una por una, con su puntuación, y marcados el final del gancho y el llamado a la acción. Que tengan la misma cantidad de palabras evita que los tiempos se corran.
5. **Encuadre:** apoyada, un tamaño por corte con los ojos empatados; en la mano, quieto. La cara se mide con MediaPipe en unos 6 cuadros por toma.
6. **Claves, logo y llamado a la acción,** con los números de [medidas.md](medidas.md).
7. **Música** con una curva de volumen en un solo tramo (`volumen_kf.py`) y **efectos** con el golpe en el cuadro exacto: el pico del sonido, no el inicio del archivo.
8. **Construir** con CapCut cerrado: `build_draft.py` → `validate_draft.py` ("ERRORES: ninguno") → `revisar_sync.py` → `restos_en_cortes.py`. Con CapCut abierto, `--fuera <carpeta>` y se escribe cuando lo cierren.
9. **Interlineado:** `juntar_lineas.py "<proyecto>"`.
10. **Revisar:** `scripts/revisar_anuncio.py "<proyecto>"`, 0 ERROR.
11. **Vista previa** a `Maquetas`. Para medir picos no hace falta el video: con la mezcla de solo sonido salen los mismos números en segundos.

## Escribir dentro de un proyecto que ya abrieron
1. `comparar_proyectos.py <lo que entregaste> "<proyecto>"`: qué cambió a mano.
2. Prueba sin escribir, y después escribe con CapCut cerrado y con respaldo.
3. Justo antes de escribir, comprueba que el proyecto no cambió desde que lo leíste. Si cambió, para y toma sus cambios primero.
4. Compara contra el respaldo: todo lo que no pidieron tiene que quedar idéntico.

## Correcciones frecuentes
| Lo que dicen | Lo que se hace |
|---|---|
| "No termina de decir la palabra" | Alargar la toma hasta que la voz se apaga y correr lo de después. Revisar los cortes de **todos** los anuncios |
| "Se traga una palabra", "se corta y sigue" | Había un arranque falso pegado: la frase entera de la última toma |
| "Los cortes se ven golpeados" | Menos cortes y tramos de corrido; en los saltos, empatar la cara |
| "La música está alta" | −4 dB en toda la curva |
| "Tiene mucho eco" | Quitar la reverberación de la voz cruda y volver a nivelar |
| "Se ve pálido" | Quitar la saturación negativa y corregir la mitad de la temperatura |
| "Los subtítulos están grandes", "se van a cortar" | Pasarle el revisor: algo se salió de la zona segura |
| "Se ven aplastados" | La escala uniforme del texto no está en 1 |
| "Los renglones se ven separados" | `juntar_lineas.py` |
| "Tapa la cara" | El texto baja: 60 px debajo del mentón más bajo del tramo |

## Trampas
**La transcripción**
- Junta un arranque repetido con la toma buena en una sola frase. Oye cada mitad.
- Inventa texto en los silencios del inicio y del final ("Gracias por ver el video", "Listo."). Duran casi cero o tienen probabilidad baja.
- Junta palabras dobles ("Si se") y se come repeticiones cortas. Antes de entregar, confirma las frases dudosas con el modelo grande.
- Las cifras ("10.000") pierden el punto si se quita la puntuación.

**Los cortes**
- Con viento, o con ruido de sala alto, la herramienta cree que todo es voz y no quita pausas: si el plan dura lo mismo que el clip, es eso.
- Alargar una toma sin correr lo de después desincroniza logos, efectos y subidas de música.
- CapCut redondea todo a cuadros (1/30 s) y deja solapes de 1 microsegundo entre textos: recorta cada final al inicio del siguiente.

**El encuadre**
- Sin camisa o de lejos, el detector confunde el torso con la cara. Compara con los ojos de la pose.
- La caja de la cara no incluye pelo ni orejas: suma 15 % a cada lado.
- Un clip grabado de lado se corrige sin recodificar: `ffmpeg -display_rotation -90 -i <clip> -c copy <nuevo>`.

**La vista previa**
- No muestra la escala uniforme mala ni el interlineado: eso lo ve el revisor.
- Una vista vieja no sirve para juzgar tamaños.
- El celular graba en HDR: sin la conversión de color, la vista sale más oscura que el video.
