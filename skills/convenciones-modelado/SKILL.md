---
name: convenciones-modelado
description: Convenciones del equipo para dibujar y armar modelos Vensim de DiagnoSim. Leer antes de crear o modificar cualquier .mdl en modelos/.
---

# Convenciones de modelado: DiagnoSim

Reglas acordadas con el equipo. Se aplican a todo modelo nuevo o modificado en `modelos/`.

## 1. Conexiones entre stocks: variables sombra
- **Nunca** una flecha que cruce todo el diagrama: lo que se usa lejos de donde está se resuelve localmente, al lado de quien lo usa (ver las dos reglas siguientes).
- Solo se repiten **stocks**, como sombra (`<NOMBRE>`). Una auxiliar no se repite: si hace falta en otro sector, se arma **otra auxiliar con nombre propio**, como texto normal, alimentada por sombras de los stocks que la componen (p. ej. *Atractivo para médicos y obras sociales*, junto a esos stocks, en lugar de repetir *Atractivo de nuestro centro de diagnóstico*).
- Cuando una variable usa un stock que está en otro sector del diagrama, ese stock se trae como **variable sombra** (`<NOMBRE DEL STOCK>`), ubicada al lado de la variable que lo usa.
- No se tiran flechas de información largas que crucen el diagrama desde el stock original.
- La sombra es solo visual: la ecuación es la misma que si la flecha saliera del stock.
- Excepción: los **caños** (flujos) entre stocks de una misma cadena (p. ej. PACIENTES POTENCIALES → *Nos eligen* → PACIENTES) siguen siendo caños, no sombras.

En el `.mdl`, una sombra es un registro de sketch `10,<id>,<Nombre>,x,y,w,h,8,2,0,3,-1,0,0,0,128-128-128,0-0-0,|||128-128-128,...` (shape 8, bits 2; gris).

## 2. Ingresos a un stock: desde una nube
- Un flujo de ingreso se dibuja **nube → caño → válvula → flecha al stock**.
- Si el ingreso depende de otro stock (p. ej. *Abandonan por demora* depende de PACIENTES), ese stock entra como **variable sombra** a la válvula, no con un caño desde el otro stock.
- Se deja espacio entre nube, válvula y stock (≈ 90 px) para que el caño se lea.

## 3. Vista de trabajo
- Todo el modelo se dibuja en **View 1**. Si el `.mdl` tiene más vistas, los objetos nuevos se insertan al final de la sección `*View 1` (antes de `*View 2`), nunca al final del archivo.
- Cada vista numera sus objetos por separado: un objeto de una vista no puede apuntar a ids de otra.

## 4. Alcance de cada cambio
- Agregar **solo** lo que el equipo pidió. Si hace falta una dependencia, un stock o una variable extra, se **propone y se consulta** antes de dibujarla.
- Las dependencias que se agregan se dibujan siempre con su flecha en el diagrama y la ecuación lista exactamente esas causas.
- Antes de entregar un `.mdl`, verificar que haya un solo encabezado `Sketch information` / `V300` y que todos los objetos nuevos estén dentro de `*View 1`.
- **No cargar ecuaciones** (ni valores, ni unidades) hasta que el equipo lo pida. Solo se mantiene la lista `A FUNCTION OF(...)` que Vensim escribe al dibujar las flechas, para que coincida con el diagrama.
