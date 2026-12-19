# Medidas de los anuncios

Lo que se midió en los diez anuncios aprobados de la última ronda. Vale para CapCut y, con la columna en píxeles, para cualquier otro editor (Remotion, After Effects, Premiere).

## Lienzo
| Qué | Valor |
|---|---|
| Formato | 3:4, **1440×1920**, 30 fps |
| Escala base del clip vertical 9:16 | 1,38 en CapCut (llena el 3:4 con margen para mover la cara) |
| Duración | De 33 a 65 s; la última ronda, de 33 a 54 s |
| Recorte a 9:16 | Se conserva x 180–1260 |
| Recorte a 1:1 | Se conserva y 240–1680 |
| **Zona segura de los textos** | **x 270–1170, y 270–1650** (90 px adentro del recorte a los lados y 30 arriba y abajo) |
| Renglón más ancho | 52 % del lienzo = 749 px |

## Cómo pasar de CapCut a píxeles
- Posición: `y` de CapCut va de −1 (abajo) a 1 (arriba). Centro en píxeles = 960 − y × 960.
- Alto de un renglón = 82,5 px × escala (tamaño 10 en CapCut). Con Montserrat Bold, eso es un `font-size` de **67,7 px × escala**.

## Textos
Todo en **Montserrat Bold**, tamaño 10 en CapCut, centrado.

| Texto | Escala | Letra (px) | Centro | Detalle |
|---|---|---|---|---|
| Subtítulo y gancho | 1,0 | 68 | y −0,29 = 1238 px | Selfie muy de cerca: −0,45 = 1392 px |
| Palabra clave, básico | 1,5 | 102 | −0,31 (un renglón) o −0,38 (dos) | La larga se achica hasta caber: 1,3 |
| Palabra clave, dinámico | hasta 2,0 | 135 | −0,33 o −0,42 | Entra de 116 a 100 % |
| Llamado, renglón 1 | 1,2 | 81 | −0,30 = 1248 px | Blanco |
| Llamado, renglón 2 | 1,4 | 95 | −0,42 = 1363 px | Color de la marca; 8 px debajo del otro |
| Tarjeta, frase chica | 0,95 | 64 | +0,20 a +0,26 | Solo dinámico |
| Tarjeta, palabra gigante | hasta 2,2 | 149 | Debajo de la frase chica | MAYÚSCULAS |

- **Tope de lo que crece hacia abajo** (claves, llamado): y 1640 px.
- **Distancia al mentón:** 60 px las claves y el llamado, 40 px el logo. Se mide el mentón más bajo mientras el texto está en pantalla.
- **Interlineado** de los textos de dos renglones: −0,13 en CapCut (lo normal es 0,02). En CSS, `line-height` cerca de 1,0.
- **Sombra:** opacidad 0,40, desenfoque 0,80, distancia 4. Con ropa blanca, opacidad 0,80.
- **Escala uniforme en 1** en todos los textos. La escala va en el clip; si se pone en los dos lados, la letra sale aplastada.

## Logo
| Qué | Valor |
|---|---|
| Ancho visible | 50 % del lienzo (720 px) si es compacto; hasta 62 % (893 px) si es un renglón largo |
| Escala en CapCut | ancho deseado × (ancho del PNG ÷ ancho del dibujo sin el borde transparente) |
| Lugar | Centrado en x; su tope, 40 px debajo del mentón. Sin medida: y −0,36 |
| Duración | 1,3 s (0,9 como mínimo) |
| Entrada | "Aparición progresiva" 0,35 s y tamaño de 86 a 100 % |
| Salida | Se desvanece en los últimos 0,25 s |
| Entre dos logos | 3 s o más |

## Tiempos
| Qué | Valor |
|---|---|
| Pausa máxima, cámara apoyada | 0,35 s |
| Pausa máxima, cámara en la mano | 0,8 s |
| Aire antes de la primera palabra | 0 |
| Aire después de la última | De 0,3 a 0,8 s |
| Subtítulo más corto | 0,3 s |
| Voz después del llamado para dejarlo hasta el final | Hasta 4,5 s |
| Tarjeta | 1,2 s como mínimo, y la última palabra se ve 0,6 s |
| Toma de b-roll | De 0,6 a 1,2 s; 2 o 3 seguidas |
| Corte con zoom (cámara apoyada) | Cambio de tamaño de ×1,25 o más |

**Cámara apoyada o en la mano:** movimiento del fondo entre cuadros, en las franjas de los lados, a 4 cuadros por segundo y 270 px de ancho. Apoyada da 0,3–0,4 px; en la mano, 5 o más. El límite es **1,5**.

## Sonido
| Qué | Nivel |
|---|---|
| Voz | −13 LUFS dentro del archivo, con limitador; queda cerca de −14 en la mezcla |
| Música | −21 LUFS en el tramo que suena |
| Música en el gancho | +2 dB, y vuelve a su nivel 1 s antes del primer logo (máximo a los 10 s) |
| Música con cada logo | +3 dB: sube 0,4 s antes y baja en 0,8 s |
| Música desde el llamado | −1,5 dB |
| Entrada y salida de la música | 0,3 s y 2 s |
| "Está alta" | −4 dB en toda la curva |
| Pico de la mezcla | −0,3 dBFS como máximo |
| Final de palabra en un corte | La voz que sigue al corte, por debajo de −28 dBFS |

**Efectos,** medidos en ventanas de 400 ms (la voz va cerca de −14 dBFS):

| Efecto | Nivel |
|---|---|
| Whoosh grave del logo | −19 |
| Entrada a una tarjeta | −22 |
| Golpe en la tarjeta negra | −16 |
| Golpe limpio en la tarjeta blanca | −17 |
| Salida de una tarjeta | −19 |
| Cambio de sección y llamado a la acción | −16 |
| Sonido que sube al logo o al llamado | −26 |

## Color de la piel
En las mejillas, sobre la toma ya ajustada: rojo ÷ verde y azul ÷ verde. Guarda los valores de los anuncios que gustaron y compara los nuevos. Corrige **el 50 %** de la diferencia, solo en rojo y azul, con el verde igual. Ajuste del clip en exteriores: brillo entre −0,03 y +0,03, contraste 0,06–0,08, saturación +0,06, sombras +0,16.
