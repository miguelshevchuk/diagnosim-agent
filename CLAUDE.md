# DiagnoSim: contexto del proyecto

Agente para el TP grupal de **Pensamiento Sistémico** (ITBA). Su objetivo es entender y armar en **Vensim** el modelo de dinámica de sistemas del flujo de atención de una **clínica de diagnóstico por imágenes**.

> Leer este archivo y `skills/convenciones-modelado/SKILL.md` antes de tocar cualquier modelo.

## Estructura

| Carpeta | Qué hay |
|---|---|
| `fuentes/` | Bibliografía de la materia convertida en notas propias (`notas/`), con `INDICE.md` (conceptos → nota y página) e `indice.json`. Es la **fuente de verdad** teórica. |
| `modelos/` | `DIAGNOSTICO POR IMAGENES.mdl`: el **único** modelo vigente, armado por el equipo. |
| `decisiones-modelado/` | Un `.md` por stock con las decisiones de modelado y su porqué. |
| `skills/` | `convenciones-modelado/SKILL.md`: reglas de dibujo y de trabajo acordadas. |

## Herramientas

- **Vensim PLE x64** (Windows), en `C:\Program Files\Vensim\venPLE64.exe`.
- **vensim-mcp** (Cybing521, fijado al commit `b95fa530c0ef32edf290f667be18d973d8984cae`), configurado en `claude_desktop_config.json` vía `uvx`.
  - *Por qué:* permite generar, validar y previsualizar `.mdl`. Se revisó el código antes de instalarlo (sin llamadas de red, una sola dependencia) y se fijó la versión porque es un proyecto alfa de un solo autor.
  - **Limitación:** no detecta Vensim (busca `Vensim*.exe` y el ejecutable es `venPLE64.exe`), así que no puede abrir modelos en Vensim. Con PLE tampoco hay simulación por lotes. Para eso hay que abrir el modelo a mano.

## Fuentes (bibliografía)

- 34 textos: módulos de cátedra 01–12, guías de lectura de las unidades 3 y 4, clase 1, Sterman (caps. 3–8 y 21), Warren (caps. 3, 4, 6, 7 y 9), Morecroft (cap. 3), Meadows (caps. 1 y 2), Senge (caps. 4, 5 y 17), Kim (arquetipos) y Merrit (I y II).
- **Decisión:** no copiar los PDF ni el texto completo. Se extrajo la información en notas propias, parafraseadas, con página, y se armó un índice por concepto.
  - *Por qué:* lo pidió el equipo (las copias textuales no servían para consultar rápido) y así se respeta el copyright.
- Las carpetas `fuentes/pdf/` y `fuentes/texto/` quedaron de una primera copia y se deben borrar a mano.
- Sterman cap. 5 es un extracto: empieza a mitad de la sección 5.1. La clase 1 es casi toda imágenes.

## Cómo se trabaja (acuerdos del equipo)

1. **Paso a paso, sector por sector.** Primero se modela el proceso base. La propuesta del TP (automatización e IA) queda para después.
   - *Por qué:* antes de decidir palancas hay que tener el proceso actual representado.
2. **No agregar nada sin consultar.** Se dibuja solo lo pedido. Lo extra se propone y se espera la confirmación.
   - *Por qué:* el agente agregó dependencias, stocks y variables por su cuenta, y el equipo tuvo que sacarlos.
3. **Revisión antes de cada cambio en el archivo.** El agente trabaja sobre la última versión guardada por el equipo (la vuelve a leer antes de cada cambio) y verifica antes de entregar que haya un solo encabezado `Sketch information` y que todo esté en la View 1.
   - *Por qué:* hubo dos roturas del modelo: objetos agregados en una View 2 vacía y un encabezado de sketch duplicado. En los dos casos Vensim descartó las canillas.
4. **Ecuaciones como `A FUNCTION OF(...)`.** Por ahora el modelo es estructural, sin valores ni unidades.

Las reglas de dibujo (sombras solo para stocks, sin flechas que crucen todo el diagrama, ingresos desde una nube, todo en la View 1, palabras sin cortar) están en `skills/convenciones-modelado/SKILL.md`.

## Decisiones de modelado

Están aparte, en `decisiones-modelado/`: un archivo por stock con sus entradas, salidas, dependencias y el porqué de cada decisión. `decisiones-modelado/README.md` tiene las decisiones generales y el índice.

## Pendientes

- Revisar en el modelo actual: *Facturación* usa el stock PACIENTES (personas esperando) y no el flujo de atendidos. Además, en unidades, pacientes × prácticas × $ no da $/mes.
- Decidir si los abandonos deben restar de PACIENTES.
- Las salidas que hoy no tienen causas: renuncias, *Realizaron su práctica con nosotros*, *Venta*, *Alquiler a terceros*, *Condiciones ofrecidas*, *Mantenimiento*, *Tiempo* y *Uso*.
- Agregar capacidad (equipos y técnicos) que limite *Realizaron su práctica*.
- Cargar valores, unidades y valores iniciales. TIME STEP = 1 mes es grande: conviene 0,25.
- Después del modelo base: los frentes de automatización e IA de la propuesta del TP.
