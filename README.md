# Editar anuncios con IA (skill de Claude Code)

Una skill para **Claude Code** que edita anuncios pagados en **CapCut**: una persona hablando a cámara, en 3:4, que también funciona recortado a 1:1 y 9:16.

Las reglas salieron de más de 40 anuncios reales, corregidos uno por uno por quien los aprobaba. Cada regla trae su porqué, y las que dejaron de valer están anotadas para no volver a ellas.

## Qué hace
- **Separa los anuncios de los ensayos** y junta los clips que son uno solo.
- **Corta sin que se note:** cada frase sale entera de una sola toma, ninguna palabra queda a medias y la cámara en la mano se queda quieta.
- **Pone los textos:** gancho en mayúsculas, subtítulos, palabras clave grandes, tu logo en cada mención y el llamado a la acción hasta el final.
- **Mezcla el sonido:** la voz manda, y la música sube en el gancho y con el logo.
- **Cuida el recorte:** ningún texto se corta al pasar el anuncio a 1:1 o 9:16.
- **Revisa antes de entregar:** un programa mide tu proyecto de CapCut y te dice qué rompe las reglas y en qué segundo.
- **Aprende de ti:** cuando apruebas o corriges, compara tu versión con la suya y guarda la regla.

## Lo que necesitas
1. **Claude Code**, con un plan de Claude de pago.
2. **CapCut** de escritorio.
3. **La skill editar-videos**, que trae las herramientas que escriben el proyecto: [kit-editar-videos-ia](https://github.com/lichtnicolasoficial-hub/kit-editar-videos-ia). Instálala primero.

## Instalar
1. En esta página, **Code → Download ZIP**, y descomprímelo.
2. Doble clic en el instalador:
   - **Windows:** `instalar.bat`.
   - **Mac:** `instalar.command`. Si no lo deja abrir: clic derecho → **Abrir** → **Abrir**.
3. Abre Claude Code y escribe `/editar-anuncios`.

La primera vez te pregunta por tu marca, tu logo, tu color y dónde guardas los clips. Eso queda solo en tu computador.

Hecho y probado en Windows. En Mac todavía no se ha probado.

## Cómo se usa
- *"Estos son los clips de la campaña, edítalos"*, con la ruta de la carpeta. Arma el primero completo, lo corriges, y sigue con los demás.
- *"La música está alta en el 3"*. Cambia solo eso, dentro de tu proyecto y con respaldo.
- *"Revisa este anuncio"*. Lo mide sin tocarlo.

El revisor también se puede usar solo:
```
python skills/editar-anuncios/scripts/revisar_anuncio.py "Nombre del proyecto de CapCut"
```

## Qué hay aquí
| Archivo | Qué es |
|---|---|
| [SKILL.md](skills/editar-anuncios/SKILL.md) | Los pasos, de la carpeta de clips a la entrega |
| [reglas.md](skills/editar-anuncios/references/reglas.md) | Todas las reglas con su porqué, y las que ya no valen |
| [medidas.md](skills/editar-anuncios/references/medidas.md) | Tamaños, alturas, tiempos y niveles, en CapCut y en píxeles |
| [variantes.md](skills/editar-anuncios/references/variantes.md) | Básico, dinámico, presencial con póster, orgánico y testimonio |
| [armado.md](skills/editar-anuncios/references/armado.md) | Cómo se arma en CapCut, y las trampas |
| [revisar_anuncio.py](skills/editar-anuncios/scripts/revisar_anuncio.py) | El revisor |

**Si no usas CapCut,** las reglas y las medidas en píxeles sirven igual para otro editor.

**La música** no viene en el kit. En un anuncio pagado, usa canciones con licencia para publicidad.
