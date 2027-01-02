# A.R.G.U.S. para nivel avanzado

Para quienes buscan errores por su cuenta en el mod Star Trek: New Horizons (STNH) y gestionan muchos informes. No necesitas nada más que Stellaris, el mod y la herramienta. La descarga, el inicio y el primer informe están en la [guía para principiantes](anfaenger.md). Todo lo relacionado con la IA y los detalles de consulta están en la [guía para expertos](experte.md).

Las carpetas, los ajustes, los casos y el archivo de inicio se siguen llamando igual que antes, aunque el nombre sea A.R.G.U.S. La herramienta nunca cambia el mod. Por eso, Fork (un programa para descargar la beta) y Steam no notan nada. Principio básico: lo que aparece en el informe está probado en el juego o demostrado en los archivos.

Escribe directamente en inglés, porque en este nivel no se traduce nada. Los textos del juego entre «…» pueden quedarse en tu idioma. En negrita van aquí los botones, áreas, campos y casillas.

- [1. La ventana](#1-la-ventana)
- [2. Caza de errores](#2-caza-de-errores)
- [3. Informe de error](#3-informe-de-error)
- [4. Discord](#4-discord)
- [5. Errores del registro](#5-errores-del-registro)
- [6. Gestionar los informes](#6-gestionar-los-informes)
- [7. Volver a probar y seguimiento](#7-volver-a-probar-y-seguimiento)
- [8. Respuestas de los desarrolladores](#8-respuestas-de-los-desarrolladores)
- [9. Sugerencias](#9-sugerencias)
- [10. Repo de informes](#10-repo-de-informes)
- [11. Versiones del mod](#11-versiones-del-mod)
- [12. Plan de pruebas](#12-plan-de-pruebas)
- [13. Después de jugar](#13-después-de-jugar)
- [14. Ajustes](#14-ajustes)
- [15. Tablas y ventanas](#15-tablas-y-ventanas)
- [16. Registro y problemas con la herramienta](#16-registro-y-problemas-con-la-herramienta)
- [17. Límites conocidos](#17-límites-conocidos)

## 1. La ventana

- Arriba está a la izquierda el mod (pasa el ratón por encima para ver la ruta completa); a la derecha, la búsqueda, el botón con tu rol y nivel, **❓ Guía** y **⚙ Ajustes**. El número de versión está abajo del todo a la derecha y en la barra de título. Al hacer clic en él se ven todas las versiones con sus cambios.
- La búsqueda encuentra lugares de la herramienta y tus casos. Escribe una palabra, también una antigua como «Informe de error», y un clic te lleva allí.
- ¿Un botón solo con un símbolo? Deja el ratón un momento encima y verás lo que hace.
- Debajo están las áreas: **🏠 Inicio**, **🐞 Caso**, **📋 Informes** (resumen de todos los casos), **🔬 Revisar el mod** (en este nivel: errores del registro), **🧪 Probar** (plan de pruebas y partidas) y **🔄 Versiones**. Lo que contiene cada área está una línea más abajo.
- Las áreas se pueden reordenar con el ratón. Si falta sitio, las últimas solo muestran su símbolo y el nombre aparece junto al ratón.
- **🏠 Inicio** muestra tarjetas para lo que haces a menudo; debajo, a la izquierda, los casos empezados y, a la derecha, lo que te espera: preguntas, informes para volver a probar y novedades del repo de informes. **Ajustar …** elige las tarjetas.
- ¿Todavía te acuerdas de las nueve pestañas de antes? «¿Dónde está cada cosa ahora?», en la búsqueda, muestra adónde ha ido todo.
- Abajo del todo se ve lo que la herramienta está haciendo (la línea de estado). **⏹ Cancelar** aparece arriba mientras hay algo en marcha que se puede parar.
- Puedes cambiar de rol y de nivel cuando quieras con el botón de arriba a la derecha, y el caso abierto se mantiene. El rol (jugador, probador de la beta, desarrollador) decide las tarjetas de «Inicio» y el orden de las áreas. Si un botón lleva a algo de «Experto», la herramienta te ofrece cambiar. Un análisis ya hecho se puede leer en cualquier nivel.

### Beta o versión pública

En **⚙ Ajustes**, en **Edición del mod**, eliges la beta o la versión pública del Steam Workshop. Al cambiar, la herramienta lo vuelve a leer todo. El caso abierto conserva su versión del mod; para la otra edición, empieza uno nuevo. «Solo nuevos» va por separado en cada edición. Un registro cuenta para la edición que estaba elegida cuando se creó. Si el mod no encaja con la versión del juego, aparece un aviso.

| En la versión pública cambia esto | |
|---|---|
| Foro | `stnh_bugs_forum`, lo abre el botón **↗ Foro** |
| Informe | igual, con la línea «Mod Edition: Public (Steam Workshop)» |
| «¿Volver a probar?» | ocultos, no hay historial de cambios |
| «Partida empezada con» | se queda vacío; escríbelo a mano si lo sabes |

Donde las guías dicen «Beta», en los demás casos se refieren a la edición elegida.

**Mis versiones del mod** en **⚙ Ajustes** → **Carpetas** admite tantas copias del mod como quieras, cada una con su nombre y lo que es. **＋ Carpeta …** añade una, **＋ Buscar todas en una carpeta …** encuentra todas dentro de una carpeta. Con **✓ Informar desde esta** eliges de dónde salen los informes. Una carpeta sin indicar cuenta como no pública. **Quitar de la lista** solo quita la entrada, nunca la carpeta. En el primer inicio la herramienta solo pregunta si algo no está claro. Un estado de desarrollo nunca pasa a ser la beta por sí solo. Si excluyes la que se está usando, la herramienta cambia a la otra.

## 2. Caza de errores

Área **🐞 Caso**. A la izquierda están los tres pasos **Describir**, **Buscar** e **Informe**, y debajo, lo que ya hay (✓) y lo que falta. Un clic te lleva al sitio. Encima pone «A continuación», con el botón que corresponde. No se bloquea nada: puedes ir a cualquier paso en cualquier momento. Este encabezado y el siguiente se llaman todavía como antes: «Caza de errores» son los dos primeros pasos e «Informe de error» es el tercero.

![Área «Caso», paso 2 «Buscar»: a la izquierda los tres pasos con marcas, en el centro las coincidencias y a la derecha los lugares con el código](../en/bilder/fortgeschritten_1.png)

### Describir

- **＋ Nuevo caso**: cada error tiene su propio caso, aunque esté en el mismo evento (un suceso del juego). Ejemplo: un nombre que falta y unas tecnologías que faltan en STH_borg.1007 son dos casos y dos informes.
- Describe el error o díctalo con Win + H. Puede que no funcione en todos los campos. Este texto será después el «Problema» del informe, así que basta con describirlo bien una vez.
- **Título:** es opcional y es el mismo que en el informe de error. Si está vacío, se usa, por este orden: tu primera línea propia, el título de la captura, el ID de evento o la clave, la fecha. Lo que vale en cada momento aparece en gris en el campo vacío. Una clave es el nombre interno con el que el mod identifica algo, por ejemplo `tr_might_5`.
- Ortografía: las palabras desconocidas del título, la descripción y el informe de error se subrayan en rojo en cuanto haces una pausa al escribir. Con clic derecho se ven sugerencias y **Recordar palabra**. No se cambia nada solo. Las claves, los ID de evento, las rutas, los comandos de texto, el texto entre comillas y todas las palabras de los textos del mod no se subrayan. El alemán lo revisa el diccionario de Windows; el inglés también, si está instalado, y si no, el vocabulario del juego. Todo sin internet.
- «¿Ya informado?» Después de la búsqueda y al cargar, aparece un aviso debajo de la lista de casos si otro caso (también del archivo) menciona el mismo ID de evento o la misma clave. Solo se miran tus propios casos, no el foro.

### Imágenes y partidas (opcional)

- En el juego pulsa Win + Shift + S y luego **📋 Imagen del portapapeles** o **🖼 Archivo …**. Usa la captura correcta: la que muestra el error, por ejemplo el tooltip (la ventanita que sale bajo el ratón) con las tecnologías, y no una ventana de evento antigua. Antes, activa en el juego `debugtooltip` en la consola; así también se ven el ID de evento y la clave interna. Escribe en la descripción lo más importante de la imagen.
- Cada imagen nueva se añade. Con ◀ ▶ pasas de una a otra y con ✕ quitas la que se muestra.
- **💾 Evaluar partidas …** es muy recomendable para errores de la mecánica del juego.
  - Con una partida, la pestaña **Partidas** muestra el estado de tu imperio: origen, principios, reservas e ingresos de cada recurso, políticas y tecnologías.
  - Con dos (Ctrl + clic, antes y después del error, lo más cercanas posible) muestra qué ha cambiado en tu imperio: tecnologías, tradiciones, modificadores, flags (marcas en el script), variables, recursos, eventos disparados y pendientes e imperios destruidos. Si el evento encontrado concede algo, aparece como hallazgo verificado si ha llegado. Las partidas pasan automáticamente al informe de error.
  - Planetas: si en la descripción o en los términos de búsqueda hay un ID del tooltip de depuración (`[ID: #8258]`), la herramienta muestra la clase, el propietario, la estación y los yacimientos de ese planeta, con sus definiciones. También avisa si falta la estación adecuada o si el recurso está oculto para tu imperio (`visibility_prerequisite`).
  - Tecnologías: si el caso nombra una tecnología (una clave como `tech_…` o el nombre del juego entre comillas), aparece como hallazgo verificado si tu imperio la ha investigado. Para eso basta una partida en el informe de error; si hay varias, cuenta la última.

Para recoger datos mientras juegas: partida, captura con `debugtooltip` y una frase de nota. Guarda los registros antes del siguiente inicio del juego, porque Stellaris los sobrescribe. En multijugador la consola está desactivada y `debugtooltip` no funciona. Entonces cuentan `error.log` y `game.log`.

### Buscar en el mod

**🔎 Buscar en el mod** tarda unos segundos. La herramienta saca los **Términos de búsqueda:** de la descripción y puedes cambiarlos. Después, en **Coincidencias** aparece lo que se ha encontrado:

- el evento con sus textos, el disparador, las tecnologías concedidas con su `potential` (la condición en la que existen) y las líneas de registro;
- «HALLAZGOS VERIFICADOS», por ejemplo «marcador vacío en el juego» o «$clave$ no existe»;
- la «CADENA DE ACTIVACIÓN», si en la descripción hay una clave interna (p. ej. `PLANET_KILLER_SUPER_BIO_INFEST_0`, da igual usar mayúsculas o minúsculas): objeto → on_action (disparador del juego) → evento → efectos. En errores de mecánica también avisa de cosas raras en el script, p. ej. ramas vacías en `random_list`. Son pistas sobre el punto, y no todas son errores;
- la «REVISIÓN PREVIA»: en cada búsqueda, la herramienta consulta por sí misma todo lo que se puede consultar con seguridad. Qué es exactamente está en la [parte de consulta para expertos](experte.md#la-revisión-previa-en-detalle).

«¿Querías decir …?» Si en el caso hay una clave o un ID de evento que no existe ni en el mod ni en el juego base, debajo de los términos de búsqueda aparecen hasta tres nombres parecidos. Un clic lleva uno a la búsqueda y busca de nuevo. La descripción solo cambia si marcas la casilla de debajo. **es correcto** significa: está bien escrito y la clave falta de verdad.

La pestaña **Dependencias**, junto a las coincidencias, muestra: quién dispara el evento, qué necesita, qué establece y qué dispara.

- Despliega una línea con la flechita y verás las contrapartes con archivo y línea. Al hacer clic en una línea, el punto del código aparece debajo.
- «⚠ no se encontró ningún punto» es una pista, no una prueba: algunas cosas las pone el propio juego.
- **incluir entradas menores** muestra también tipos de imperio, efectos y cosas parecidas. Arriba se puede escribir cualquier ID de evento.
- La lista completa está, para cada caso, como `abhaengigkeiten_<Event>.csv` en la carpeta de depuración.
- Se leen el mod sin cambios y el juego base (vanilla), no tu mod de prueba.

Poco espacio: en pantallas pequeñas se pliegan solos primero los textos de ayuda y luego la vista previa de la imagen; después se puede desplazar la columna izquierda. **ⓘ** y **▾ Vista previa** activan y desactivan ambas cosas a mano. Las líneas entre la descripción y los resultados se pueden arrastrar; con doble clic vuelven a su sitio.

Un clic en un resultado muestra solo ese lugar. **← Todas las coincidencias** encima (o Esc) te devuelve al texto completo, a donde estabas leyendo.

### Continuar al informe

**Continuar al informe** lleva al tercer paso. Cuando el caso ya está informado, arriba pone **💬 Desarrollador …**, y detrás, si hay un mensaje esperando o si debes volver a probar ([sección 8](#8-respuestas-de-los-desarrolladores)).

### Buscar errores similares

**🔁 Buscar errores similares** (encima de las coincidencias) busca en todo el mod más errores del mismo tipo. De momento hay un tipo: marcadores en textos cuyo objetivo nunca se guarda, p. ej. `[ziel_x.GetName]` sin `save_event_target_as = ziel_x`.

- Es una sospecha, no una prueba. En gris aparece lo que probablemente es inofensivo o ya tiene un caso.
- Los hallazgos con la misma causa son una sola línea y se convierten en un único borrador. Abajo pone cuántos saldrán. Para lo ya conocido no se crea ninguno.
- **Nota** indica qué más hay en el script sobre ese nombre: solo puesto como flag, guardado comentado, un nombre parecido (¿error de escritura?).
- En «Informes», los borradores se llaman **encontrado automáticamente**. Nunca se informa nada solo. En el menú del clic derecho se pueden eliminar todos juntos; lo ya informado se conserva.

## 3. Informe de error

Área **🐞 Caso**, paso **Informe**. En el centro están los campos en cuatro bloques: «Caso», «Dónde y cuándo», «Partida» y «PC». En una ventana estrecha hay menos columnas. A la derecha ves lo que aún falta y la publicación terminada.

1. **⇦ Tomar del caso** trae el título, el evento, el problema (tu texto), la partida y la captura. Los hallazgos verificados se quedan aquí, en **Coincidencias**, porque están en alemán.
2. Rellena los campos en inglés.
   - **Tipo de error** (opcional): texto, evento, cierre del juego, equilibrio o gráficos. Así solo se ven los campos necesarios y **▸ Más campos** muestra el resto. Lo que ya está rellenado sigue a la vista.
   - **Imperio**: tras la primera letra salen sugerencias, primero de tus casos, luego de tus partidas y luego los imperios del mod. También puedes escribir libremente.
   - Además, año, mapa (1400+ Map, 1400+ Map with borders o 3K Map), «Qué / dónde», «Responsable», última acción y último evento.
   - **Partida empezada con** es la versión del mod con la que se empezó la campaña. Se lee de la carpeta .git de la beta (allí está el historial del mod), con las últimas 6 versiones.
   - **Ajustes de la partida**: la herramienta los lee del guardado: dificultad, agresividad de la IA y todo lo que se aparta de lo habitual, también los ajustes del mod como «Canon Mode». **⚙ Todos …** muestra el resto. Los nombres están en inglés, como en el juego.
   - **Modo de juego** está en un jugador o multijugador. La herramienta lo lee de la partida y puedes cambiarlo.
   - **Sistema operativo** lo escribe la propia herramienta, p. ej. `Windows 11 25H2`; en Linux, también el entorno de escritorio y si Stellaris se ejecuta directamente o con Proton. ¿Jugaste en otro PC? Entonces cámbialo en el campo.
   - **Stellaris de** indica la tienda: Steam, GOG, Microsoft Store / Game Pass u other. Si la herramienta no está segura, el campo se queda vacío. Al informe solo va el nombre de la tienda, nunca la carpeta.
   - **Tarjeta gráfica** y **Memoria RAM** van solas al informe en cierres del juego y errores gráficos; en los demás casos, con la casilla **En el informe**. Si hay varias tarjetas, elige la que usa Stellaris; la herramienta la recuerda. En Linux escribes tú la tarjeta. La herramienta no lee números de serie ni nombres de equipo.
   - «PC» se puede plegar, y al lado aparece en breve lo que contiene. Aun así, todo se incluye. Si allí falta el sistema operativo, el modo de juego o una tarjeta gráfica que hace falta, se despliega solo.
   - **Necesita una partida nueva**: márcala si una corrección no tiene efecto en una partida en curso, ver la [sección 11](#11-versiones-del-mod).
3. Escribe los textos.
   - El resumen o la pregunta para los desarrolladores son de una a tres frases: el resultado y lo que quieres saber. Siempre aparece completo al principio de la publicación.
   - **Posible causa**, solo si puedes demostrarla. Si no hay ninguna solución probada, escribe una pregunta corta al desarrollador y desmarca la casilla **Solución probada en el mod de prueba**.
   - En el foro, el problema y la causa aparecen en un recuadro (casilla **Problema y causa en un recuadro**).
4. Las **Etiquetas** son las palabras clave del foro. La herramienta sugiere las adecuadas a partir del tipo de error, el evento, «Qué / dónde», la causa y los archivos encontrados. Si no reconoce ningún tema, solo pone «Bug». Con **🏷 Cambiar …** eliges tú, y tu elección se mantiene. **Listo** aplica lo marcado, también la sugerencia sin cambios. Esc solo cierra. Discord permite cinco por publicación, contando «Open».
5. Adjunta lo que ayude: partidas, capturas, `error.log` y el **Extracto de game.log** (líneas con el ID de evento, automático). Las imágenes de la caza de errores se añaden solas al abrir la pestaña, también las que adjuntes después. Si cambias aquí la lista a mano, se queda así y las demás las traes con **Del caso**. ✕ quita una imagen solo del informe; en la caza de errores se conserva.
6. Mira el semáforo a la derecha, encima de la publicación. No bloquea nada.
   - Naranja: falta algo necesario (título, problema, versión del mod y, con «Crash», el informe de fallo) o todavía hay texto en alemán.
   - Gris: falta la partida, la captura, los pasos para reproducirlo o el resumen, o ya hay un caso sobre esto.
   - Verde: listo.

### Cierre del juego

**💥 Adjuntar cierre de Stellaris …** aparece con cierres del juego y errores gráficos. Cuando Stellaris se cierra por un fallo, crea una carpeta en `crashes`, junto a la carpeta `logs`. En la ventana viene seleccionada la más reciente y las más antiguas están debajo. No se adjunta nada hasta que haces clic. Si el fallo es anterior a tu partida o tiene más de un día, aparece un aviso.

La carpeta va al informe como un solo `.zip`, sin nombre de usuario, nombre de jugador ni dispositivos de audio. Tu original queda como está. `minidump.dmp` nunca se incluye: contiene la memoria del equipo, también con nombres. Si algo es demasiado grande para Discord, se deja fuera y la línea de estado de abajo dice qué. Con la etiqueta «Crash», el informe de fallo es obligatorio. Si Stellaris no ha creado ninguno, marca la casilla **No hay informe de fallo**.

### ¿Error, sugerencia o pregunta?

Si tu texto suena a que algo simplemente no está incorporado («todavía falta», «muy poco», «not implemented»), encima de la publicación aparece un aviso con tres botones: **Es un error, informarlo**, **💡 Como sugerencia** (abre la vista previa de una sugerencia) y **Como pregunta** (pone «Question: » delante del título en inglés). No bloquea nada y, después de elegir, no vuelve a salir en ese caso. También aparece en la vista previa para el repo de informes.

### Datos privados

- Si en textos, registros o archivos CSV hay una ruta como `C:\Users\Name\…`, entra en el paquete como `C:\Users\<user>\…`. Lo mismo vale para `/home/Name/…` en Linux y para carpetas con tu nombre de usuario en otro sitio, p. ej. `D:\Eigene\Name\…`. El nombre del equipo pasa a ser `<pc>`. Los originales quedan como están.
- Al final, la herramienta comprueba si tu nombre de usuario sigue en algún lugar del paquete, también en los `.zip` y las partidas, y te dice el archivo. Tienes que cambiarlo tú.
- En el paquete, en los seguimientos y en el repo de informes, las imágenes se llaman `picture_1.png`, `picture_2.png`, etc. Si nombras una en el informe, allí aparece el nombre nuevo. Tus originales conservan su nombre. La herramienta no comprueba lo que se ve en las capturas.
- Las partidas del paquete son copias sin nombres de jugador; tu original queda como está. Si una partida tiene una estructura inusual, no entra en el paquete. La herramienta lo dice y te ofrece la página que lo intenta en el navegador. En una partida que solo enlazas, los nombres siguen estando.
- Si la partida ya está adjunta a un caso informado que tiene enlace, debajo de las partidas aparece «No subir, solo enlazar». Si lo marcas, la publicación lleva el enlace y el archivo no entra en el paquete. Se compara el contenido, no el nombre.

## 4. Discord

Entras en el servidor de Discord del mod con la invitación [discord.gg/pdg](https://discord.gg/pdg). **↗ Foro**, encima de la vista previa, abre el foro de errores que corresponde a la edición del caso: «stnh-beta-forum» o «stnh_bugs_forum».

1. Pulsa el botón **▶ Paso** paso tras paso y pega cada vez en Discord (Ctrl + V): palabras de búsqueda (comprobar duplicados) → título → mensaje 1 → adjuntos → los demás mensajes como respuesta. Los adjuntos también se pegan con Ctrl + V, todos a la vez (Discord admite 10 archivos por mensaje). El propio paso crea la carpeta del paquete. El botón espera los 5 segundos de bloqueo del foro.
2. Haz clic en las etiquetas que indica el último paso, por ejemplo «Open», «Bug», «Event».
3. Escribe el **Enlace a la publicación:** (en Discord: clic derecho en la publicación → Copiar enlace). Con eso el caso pasa a «informado». Más tarde lo pones en confirmado, corregido o rechazado. **↗** abre la publicación en la aplicación de Discord y, sin aplicación, en el navegador. Si pulsas Enter en el campo, se abre enseguida la vista previa para el [repo de informes](#10-repo-de-informes), si **También al repo de informes** está marcada.
4. Los casos relacionados con la misma causa (p. ej. el mismo patrón en otros eventos) se informan como respuesta en la publicación que ya existe, no como informe nuevo.

**⌨ Con la tecla F8**: marca la casilla y quédate en Discord: F8 → Ctrl + V → F8 → Ctrl + V … Una ventanita arriba a la derecha muestra lo que está copiado en ese momento y también avisos, p. ej. si hay más de 10 archivos. Después del último paso, la tecla F8 queda libre otra vez. Mientras la casilla esté marcada, F8 no responde en ningún otro programa, tampoco en Stellaris. Otra tecla: en el archivo `einstellungen.json`, en `discord_hotkey`, p. ej. `Strg+Alt+N`.

**Informe largo: publicación corta, el resto como archivo**: si el informe no cabe en un mensaje, la publicación lleva una versión recortada y el texto completo va como adjunto en `report_details.md`. El resumen siempre queda entero; solo se recortan el problema y la causa. Una solución larga va en el adjunto y la publicación remite a él. Sin la casilla, se divide en varios mensajes.

**Usar Discord** en **⚙ Ajustes** → **Mensajes** lo desactiva todo. Entonces solo se informa en el [repo de informes](#10-repo-de-informes), también los añadidos y las repeticiones de pruebas. Los enlaces que ya están en tus casos se quedan. Los desarrolladores también pueden desactivar Discord para todos; entonces se indica una vez arriba en la ventana. Si pusiste la marca tú mismo, vale tu elección.

Si la aplicación de Discord no hace nada al abrir un mensaje, haz clic derecho en el botón y elige **↗ Abrir en el navegador**. Para cambiarlo de forma permanente está **Abrir mensajes en** en los ajustes.

## 5. Errores del registro

Área **🔬 Revisar el mod**, **📄 Errores del registro**. **▶ Evaluar** lee los errores que el propio Stellaris escribe en `error.log`. En la lista también están las copias de `logs\backup`.

- Los mensajes del mismo tipo están en una línea con la cantidad, el archivo y la línea. Al desplegar se ven uno a uno.
- **Solo nuevos** (rojo): no existían con la versión anterior del mod. La comparación solo funciona cuando la herramienta conoce registros de dos versiones del mod. No cuentan los números de línea, las cifras ni los nombres de imperios y flotas. Si la lista está vacía solo por esta casilla, allí lo dice, con el botón **Mostrar todo**.
- **Solo con punto en script** oculta los mensajes sin archivo.
- «No ha vuelto a aparecer» no significa que esté corregido con seguridad: algunos errores solo salen en ciertas partidas.
- **→ Crear caso** convierte la línea elegida en un caso con el mensaje, el punto del código y el registro adjunto. La herramienta no crea casos sola. Si ya hay uno, su estado aparece en la columna **Caso**.
- Si tienes un mod de prueba en el playset (la lista de mods del launcher), sus errores también están en el registro.

## 6. Gestionar los informes

Se guarda automáticamente: poco después de escribir, tras la búsqueda, al crear el paquete, al cargar otro caso y al cerrar. La lista de casos, arriba en el área «Caso», muestra «último» y «creado», y el caso cargado está marcado con «◀ actual». Puedes cambiar de caso mientras la búsqueda está en marcha: el resultado va al caso para el que se inició.

### El resumen

El área **📋 Informes** muestra todos los casos en una tabla. En el rol «Desarrollador» se llama **✅ Tareas**, ver [Tareas para desarrolladores](#tareas-para-desarrolladores).

- Arriba filtras por estado o etiqueta, o buscas; en cada encabezado que lo permite, con **▾**, también por varios valores a la vez. Las listas desplegables de arriba muestran lo mismo; si no cabe, pone «varios». Las preguntas abiertas también se filtran en «Título». Al hacer clic en un encabezado se ordena.
- Con doble clic se abre el caso. Si estaba archivado, vuelve a la lista.
- Los archivados están ocultos. El botón a la derecha, encima de la tabla, indica cuántos son y los muestra hasta el próximo inicio, también los resultados de búsqueda. En **⚙ Ajustes** se pueden mostrar siempre con **mostrar siempre**.
- Si hay casos seleccionados (varios con Ctrl o Shift + clic), encima aparece una barra con todo lo que se puede hacer con ellos: **Fijar estado:**, **🏷 Etiquetas …** y **⧉ Unir …**. Más rápido con clic derecho → **🏷 Cambiar estado**: un clic cambia el caso. Si está en el repo de informes y tienes permisos allí, el estado se publica allí al instante, la última línea del menú lo dice antes. **↩ Deshacer** queda después un momento arriba en la ventana.

### Estado

Entre paréntesis está el nombre del foro, que también aparece al pasar el ratón:

- borrador, listo, informado (Open), confirmado, aceptado (To be Fixed)
- corregido en desarrollo (Fixed in Dev), volver a probar (Pending Beta Testing)
- corregido en parte (violeta, no existe en el foro), el tester dice: corregido (verde claro, en el foro también Pending Beta Testing)
- según lo previsto (Working as Intended), error de uso (User Error), corregido y rechazado (Closed)

«listo» significa: el informe está terminado y solo falta pegarlo. Unir no lo cambia; con el enlace pasa a «informado». «corregido» es para el cierre por parte del equipo y se puede seguir eligiendo a mano. Los casos antiguos no tienen estado hasta que eliges uno en el paso «Informe».

### Tareas para desarrolladores

¿Trabajas en el mod? Elige arriba a la derecha el rol «Desarrollador»; entonces **✅ Tareas** muestra por orden los informes abiertos del repo de informes: lo peor arriba y después los cierres del juego. Arriba filtras por área y por quién está trabajando en ello.

![«Tareas» en el rol de desarrollador: a la izquierda los informes abiertos con estado y gravedad, a la derecha el elegido con el lugar en el código y los botones](../en/bilder/fortgeschritten_2.png)

- A la derecha está el informe elegido: lugar en el código, cómo reproducirlo, partida y problema. **Siguiente ▶** pasa al siguiente.
- **🙋 Me encargo** avisa a todos de que estás trabajando en él. Si alguien se ha adelantado, no se envía nada y pone quién. **↩ Liberar de nuevo** lo retira.
- **❓ Pregunta …**, **✔ Corregido en desarrollo** e **Intencionado** ponen el estado correspondiente. La selección **Gravedad** dice lo grave que es el error. **↩ Deshacer** aparece después un momento arriba en la ventana.
- Todo esto es un comentario público con tu nombre de GitHub. Para ello debes haber iniciado sesión y tener permisos en el repo de informes. Para mirar no hace falta.
- **🌐 Traer como caso …** crea a partir de él un caso propio y **↔ Comparar el lugar** muestra el lugar en dos ediciones del mod.

### Etiquetas para muchos casos

**🏷 Etiquetas …** cambia todos los casos seleccionados a la vez. **Usar sugerencia** da a cada caso sin etiquetas su propia sugerencia; las etiquetas que ya hay se conservan. En la tabla hay una columna y un filtro para ellas. La lista de etiquetas está en **⚙ Ajustes**.

### Unir

Si varios borradores tienen la misma causa, selecciónalos y haz clic en **⧉ Unir …** (también con clic derecho). La vista previa muestra el resultado; un + marca los adjuntos nuevos. Arriba eliges el **Caso principal**, que conserva el título y el informe. Se añaden las descripciones, tareas, imágenes, partidas y archivos de los demás; lo repetido, solo una vez. Después, los demás quedan sin cambios en el archivo, y en «Ubicación» pone en cuál se han integrado. Un clic en «Abrir caso» los recupera. Los puntos del plan de pruebas apuntan después al caso principal. Un análisis antiguo se puede seguir leyendo. **⚙ Comparar ajustes …**, con clic derecho sobre varios casos marcados, muestra si se jugaron con los mismos ajustes. Es una pista, no una causa.

### Archivar y eliminar

- Clic derecho en «Informes»: mover casos al archivo o eliminarlos, también varios a la vez. Los casos eliminados van a la papelera de reciclaje de Windows junto con su carpeta. Antes sale una confirmación con todos los títulos y, si están informados, con advertencia. El registro de depuración y la carpeta del informe de error se conservan.
- **Más**, **🗄 Mover al archivo …** en la caza de errores mueve casos al archivo (`faelle\_archiv`): Sí = el caso elegido, No = todos menos el actual.
- **🗑** en la caza de errores descarta el caso abierto: tras una confirmación, va a la papelera y, si está informado, con advertencia. Si nunca se había guardado, solo se vacían los campos.

### Dónde están los casos

Cada caso tiene un archivo `faelle\<Anlagezeit>.json` y una carpeta `fallordner\<Fall-ID>`. Las imágenes y las partidas se copian allí en cuanto las adjuntas. Así se conserva el estado, aunque el juego sobrescriba un autoguardado. Si quitas un adjunto, la copia también desaparece. La misma partida en muchos casos ocupa espacio una sola vez: las carpetas de los casos comparten el archivo. Solo desaparece con el último caso que lo necesita. Las copias de versiones antiguas las junta **💾 Unir partidas idénticas** (en **⚙ Ajustes**) tras una confirmación.

## 7. Volver a probar y seguimiento

### ¿Qué debería volver a probar?

**🔁 ¿Volver a probar?** (área Informes, solo beta, después de cada versión nueva) muestra los casos informados y confirmados cuyos archivos han cambiado desde que se informaron. «cambiado él mismo» significa: justo ese evento, objeto o texto. «solo cambió el archivo» significa: otra cosa del mismo archivo. Los casos con el estado «volver a probar» aparecen solos debajo: si el error ha desaparecido, al probarlo de nuevo pasa a «el tester dice: corregido»; si no, vuelve a «confirmado». Un caso solo vuelve a salir si algo cambia otra vez después de la nueva prueba.

### Anotar el resultado

**🔁 Probado de nuevo …** está disponible para casos informados en el informe de error y en «Informes», allí también con clic derecho.

- Comprueba la versión del mod, elige el mapa (vacío si da igual), marca **en una partida nueva** si hace falta y elige **✓ Está corregido** o **✗ El problema sigue**. **＋ Otro mapa** añade una segunda línea con su propio resultado.
- Debajo, qué hay de nuevo o distinto, si quieres con imagen o partida. El anexo en inglés se compone solo.
- **✓ Anotar**, **📋 Copiar** y **🌐 Al repo de informes** guardan el resultado en el caso. Junto a «✓ Anotar» se ve antes qué estado saldrá: si todo está corregido, «el tester dice: corregido». Si funciona en un mapa y en otro no, «corregido en parte», y detrás pone «2 de 3 corregidos». Si el caso ya iba más avanzado y el problema sigue en todas partes, vuelve a «confirmado».
- Para cada mapa cuenta la última prueba con la misma versión del mod, aunque sea a lo largo de varios días. Cuando se añade el último mapa que faltaba, el caso se pone verde claro. En «Informes» ves los mapas al pasar el ratón por el estado.
- Arriba están todas las pruebas repetidas y qué mapa falta todavía con esta beta.

### Seguimiento

**➕ Seguimiento …** (en los mismos sitios, solo en casos informados): ¿te has dado cuenta de algo más después? Escríbelo en **¿Qué hay de nuevo?**, si quieres con lugar, imagen o partida. El informe y el estado se quedan como están.

- Debajo está el texto en inglés y puedes cambiarlo. En este nivel, tu texto aparece sin traducir.
- **📋 Copiar** es para el foro. Copiado no significa enviado: después marca **está en el foro**. **🌐 Al repo de informes** está disponible si el caso tiene allí un informe. Tras una confirmación, el texto queda allí como comentario y la herramienta marca la casilla sola. Lo que ya lleva tiempo en el foro puedes anotarlo aquí y marcarlo enseguida.
- Las partidas solo salen como copia sin nombres de jugador, tanto si las copias para Discord como si las subes al repo de informes. Si los nombres no se pueden quitar con seguridad, la partida no se envía y la ventana la nombra.
- En «Informes», la columna **Anexos** muestra lo que se ha añadido: «➕ 1» es un seguimiento y «🔁 1» una nueva prueba. Lo que aún no se ha enviado aparece como «abierto». Se puede filtrar por ello, también arriba en «Estado». En la ventana, lo mismo está en la columna **Tipo**.

## 8. Respuestas de los desarrolladores

Si un desarrollador escribe en el foro bajo tu publicación, pega su texto en **💬 Desarrollador …**. El botón está arriba en el área «Caso», en cuanto el caso está informado; en el paso «Informe», junto a «Estado del caso»; y en «Informes», para el caso seleccionado, allí también con clic derecho. Si el equipo pregunta algo en el repo de informes, en «Inicio» pone «1 pregunta»: un clic trae la pregunta al historial. Entre paréntesis está el número de mensajes. Así el caso tiene un historial: a la izquierda todos los mensajes y a la derecha el elegido.

- **Esto es:** elige qué tipo de mensaje es: Pregunta, Error confirmado, Solución confirmada, Ya está incorporado, Eliminado, Probar, por favor, Según lo previsto, No es un error, es una sugerencia o Solo para informar. Debajo pone cómo se sigue. Si el mensaje solo nombra parte de las claves del caso, también lo dice antes de que cambies el estado.
- Si corresponde otro estado, aparece debajo, y lo cambias con **Usar este estado**. Nunca cambia solo. Arriba en la ventana también lo ves y lo cambias; es el mismo que en el informe de error. Detrás pone cómo se llama en el foro, por ejemplo «volver a probar · Pending Beta Testing».
- Escribe tú la respuesta. **📋 Copiar respuesta** la pone en el portapapeles y, desde entonces, el mensaje cuenta como contestado. No se envía nada solo.
- «No es un error, es una sugerencia»: entonces aparecen dos botones. **💡 Continuar como sugerencia** pone el caso en «según lo previsto» y abre la vista previa de la sugerencia, o la sugerencia que ya existe. **Solo crear una sugerencia** deja el estado como está, si solo se refiere a una parte. El caso se conserva con su enlace y su historial. En «Informes», junto al estado pone «→ Sugerencia»; desde la sugerencia, **↗ Su caso** te lleva de vuelta. No se envía nada. Si el caso está en el repo de informes y tienes permisos allí, aparece además **🌐 Marcarlo también como sugerencia en el repo …**: tras una vista previa, llega allí el comentario «Kind: Suggestion» y el informe pasa a ser una sugerencia.
- **🗑 Eliminar**, encima del mensaje (o Supr sobre su tarjeta), quita solo ese, tras una confirmación. **↶ Deshacer** lo recupera mientras la ventana siga abierta.
- En «Informes», 💬 aparece delante de cada caso con mensajes, y un clic abre el historial. 💬❓ significa: una pregunta espera respuesta. El filtro **pregunta abierta** muestra solo esos. Los demás mensajes no esperan respuesta.
- El nombre del desarrollador se queda en tu PC; no va en ningún paquete ni en ninguna consulta.

## 9. Sugerencias

**💡 Nueva sugerencia** (en «Informes», en el nivel Principiante y en la caza de errores como **💡 ¿No es un error? Nueva sugerencia**) sirve para cuando algo no es un error, p. ej. un mantenimiento demasiado caro.

- Tres campos por punto: ¿Cómo es ahora? ¿Qué propongo? ¿Por qué? En inglés, por favor. **＋ Punto** permite reunir más, incluso en varios días. Se guarda solo, y con doble clic en «Informes» se vuelve a abrir la sugerencia.
- ¿Ya está resuelto? Desmarca **en la publicación** o borra el punto con ✕.
- **📊 Ingresos de la partida …** añade una línea por recurso, también varios a la vez. Los nombres son los de tu imperio, p. ej. `sr_crew` se llama «Bio-Forms» en los Undine.
- El botón **▶ Paso** copia primero el título y luego la publicación. Con la casilla **⌨ Con la tecla F8** puedes hacerlo sin salir de Discord. **Textos en recuadros** se puede desactivar. Después de copiar, pone cómo seguir: enviar, crear un hilo si quieres y anotar el enlace.
- Arriba pone a qué canal va: la beta a `stnh_beta_suggestions` y la versión pública a `stnh_suggestions`. Se queda así aunque después cambies de edición.

**💡 De este caso …** (caza de errores) convierte el caso abierto en una sugerencia. **Tomar los textos del caso** copia la descripción y el informe en los tres campos. Primero lee y cambia la vista previa, y luego acéptala. El caso se conserva; después, el mismo botón abre su sugerencia. Lo mismo se puede hacer en «Informes» con clic derecho en un caso: **💡 Convertir en sugerencia …**. Si el caso todavía es un borrador, la herramienta pregunta después una vez si quieres archivarlo.

## 10. Repo de informes

El [repo de informes](https://spock55000.github.io/stnh-reports/) es la colección pública de informes en GitHub. El camino a Discord sigue existiendo además.

### Informar de un caso

La casilla **También al repo de informes** está junto a «Necesita una partida nueva». Si está marcada, la vista previa se abre en cuanto escribes el enlace a la publicación y pulsas Enter. Si no, debajo del enlace pone «Está en el foro. ¿También en el repo de informes?» con **🌐 Vista previa e informar …**. **🌐 Informar al repositorio …**, debajo de la carpeta del paquete, abre la misma ventana. Iniciar sesión y enviar se hace como en la [guía para principiantes](anfaenger.md#para-terminar-el-repo-de-informes). Además:

- Nunca introduzcas un código que te haya enviado otra persona. El acceso se guarda en el almacén de credenciales de Windows, y **Cerrar sesión de GitHub** lo borra.
- Antes de crear nada, la herramienta comprueba en GitHub si ya hay un informe de esa publicación. En ese caso no crea otro y solo recuerda el enlace. Si la comprobación falla, no se informa. Después, en el caso pone «✓ En el foro y en el repo» con los dos enlaces.
- Si otra persona escribió el informe que hay detrás de tu enlace, la herramienta pregunta: ¿eres tú? Un «Sí» recuerda el nombre si el informe viene de Discord, y no vuelve a preguntar nunca. Si solo es el mismo error, el caso sigue unido a él. Si el enlace era erróneo, el caso vuelve a ser un borrador. Hasta que respondas no se envía ningún estado. Tus nombres están en **⚙ Ajustes** → **Mensajes**, en **Tu nombre en informes antiguos**.
- Si el caso ya va más allá de «informado» y tienes permisos en el repo, el estado se puede enviar enseguida como comentario. La tarjeta gráfica y la memoria RAM van incluidas si están en el informe de error.
- Después de informar, la ventana dice qué archivos te falta adjuntar, con botones para la carpeta y el informe. Arrástralos en el navegador a un comentario y marca **adjuntado**.
- Las partidas ya están en la carpeta como copia sin nombres de jugador, comprimidas en .zip, porque GitHub no admite .sav. Si una partida tiene una estructura inusual, la herramienta no crea una copia limpia y te remite a la página [files.html](https://spock55000.github.io/stnh-reports/files.html). Los registros siempre van por esa página. Un volcado de la memoria (`minidump.dmp`) nunca se envía.
- La herramienta adjunta las imágenes sola si tienes una versión reciente del programa GitHub CLI (`gh`) y puedes escribir en el repo. Antes puedes ver y desmarcar cada imagen. Si no, aparecen en la lista con lo demás.
- **📎 Añadir archivos después …** (en «Comparar», en «Solo tuyo») muestra todos los informes a los que aún les faltan archivos.

### Comparar

**🔄 Comparar** (arriba en «Informes») compara tus casos con el repo de informes, solo leyendo. La relación se hace por el enlace a la publicación.

- **Informes nuevos en el repositorio**: trae los marcados, también varios a la vez. Si detrás pone «Quizá lo mismo que», se trata del mismo evento o de la misma clave.
- **Estados más nuevos en el repositorio**: allí ha cambiado algo, en tu PC no. **Aceptar todos** los pone en tu PC, **↩ Deshacer** lo revierte. En **Distinto en ambos lados** está lo que cambió en ambos lados; solo entonces tienes que decidir. Se propone el más avanzado de los dos.
  - **El del repo** toma el estado de allí. **Conservar solo aquí** no cambia nada en el repo, y la herramienta no vuelve a preguntar hasta que cambie uno de los lados. **Más tarde** lo deja para la próxima comparación. Con la casilla **Mostrar los ya decididos** vuelve a aparecer una línea.
  - **🌐 Enviar el mío al repo …** también funciona con varios seleccionados: una ventana muestra todas las líneas con el estado antiguo y el nuevo. Solo el clic de allí escribe los comentarios, uno tras otro con una pausa corta. **Parar** se puede usar en cualquier momento. Si hay un error, se para solo y dice qué se ha enviado ya. Para esto tienes que haber iniciado sesión en GitHub y tener permisos en el repo de informes; si no, allí aparece el motivo.
  - Lo mismo existe en el caso: si en el repo hay otro estado, en el informe de error aparece **🌐 Pasar también el estado al repo …**.
- **Respuestas del equipo**: comentarios que el equipo ha escrito en el repo de informes bajo tus casos. **💬 Poner en el historial** lleva los marcados al historial con el desarrollador, con nombre, fecha y una opción ya elegida en «Esto es:». **No hace falta** los oculta. Cada comentario llega solo una vez. Los tuyos, los del bot y las líneas sueltas como «Status: Fixed» no aparecen aquí, y el estado no cambia solo. Lo mismo vale para tus sugerencias; allí aparecen después en **💬 Respuestas**.
- **Solo tuyo**: casos informados que faltan allí. **🌐 Informar …** abre el caso con la vista previa. **🌐 Informar de los que faltan …** muestra una lista de todos los casos con publicación en Discord, o solo los seleccionados si marcas varios y haces clic en «Informar …». Al hacer clic en una línea se ve exactamente el texto que se hará público. Donde hay algo llamativo (restos en alemán, tu nombre de usuario, quizá ya existe), la casilla no está marcada. Solo **🌐 Informar 12 en público** (el número es el de los marcados) los envía, uno tras otro con una pausa corta. **Parar** se puede usar en cualquier momento, y la próxima vez sigue con el resto. También aquí la herramienta comprueba antes de cada informe si ya existe.
- **Borrado del repo** aparece cuando uno de tus informes ya no existe allí. Elige para cada caso **Desvincular del informe**, **Informar de nuevo …**, **Dejar como está** o **🗑 Caso a la papelera …**. Nada cambia solo, y a los informes borrados ya no se envía nada. Después de separarlo, la herramienta pregunta si el caso también debe ir a la papelera.
- Después, en «Informes», las columnas **N.º repo** y **De** muestran lo que hay allí. El nombre se queda en esa lista; no va a ningún caso, paquete ni consulta a una IA. Si el repo ya conoce un evento, el informe de error lo indica debajo del semáforo.
- Al iniciar y después cada 30 minutos la herramienta mira por sí sola, solo para leer. Entonces el botón muestra un número. En **⚙ Ajustes** → **Mensajes** lo desactivas (**Buscar informes nuevos al iniciar**) o cambias el intervalo (**Después volver a mirar cada**). A tus casos no llega nada hasta que haces clic. Si otra persona cambió el estado allí, aparece en esta lista con 🌐 delante. La herramienta también mira al abrir la lista, como mucho cada cinco minutos.
- Para desarrolladores: si abres un informe que sigue en «Abierto», puede pasar solo a «Visto» en el repo de informes, visible para todos. La primera vez, la herramienta pregunta. Después, **↩ Deshacer** se ofrece cada vez, y hay un interruptor en **⚙ Ajustes** → **Mensajes**. 👀 muestra en «Informes» y al comparar lo que alguien del equipo ya ha visto.

### ¿Sigue vigente un informe?

**¿Sigue vigente? …** muestra en una ventana grande si han cambiado los puntos que menciona un informe: a la izquierda los puntos, a la derecha «Entonces» y «Ahora» lado a lado, los cambios en color y con signos. El botón está al comparar, en el grupo de pruebas y con un clic derecho en los casos con informe. En los casos sin informe y en las coincidencias, el mismo camino se llama **↔ Comparar con otra versión**. Es solo una comparación, sin IA, y el resultado se queda en tu PC. Cambiado no significa corregido: solo el juego muestra si un error ha desaparecido de verdad, y para eso está **✅ Al plan de pruebas**. Si la edición informada no está en tu PC, eliges otra arriba. Cuando llega una beta nueva, una franja en la parte superior de la ventana ofrece comprobar de una vez todos los informes abiertos. A mano se hace al comparar con **¿A qué informes afecta la nueva beta? …**, también para los informes no descargados.

### Traer un caso

**🌐 Traer caso …** (arriba en «Informes») abre un informe del repo de informes como caso propio: escribe el número o el enlace, míralo y pulsa **Crear caso**. Vienen el título, los textos, las etiquetas, la versión, el mapa, el imperio, el estado y el enlace.

- La herramienta solo descarga adjuntos e imágenes si aceptas. Antes se ven el nombre y el tamaño. Solo se descarga de GitHub y solo lo que se reconoce como imagen, texto, archivo comprimido o partida.
- Si ya hay un caso de ese informe, se puede completar: solo recibe lo que le falta y tus textos se conservan.
- El texto es de otras personas, y el caso también lo indica. Solo se lee, no se envía nada.

## 11. Versiones del mod

El área **🔄 Versiones** muestra lo que es distinto entre dos ediciones del mod. **A** y **B** tienen cada uno su selección, que despliega una lista: todas las ediciones de tus ajustes y, debajo de cada una, sus versiones con número y fecha. Arriba escribes una parte del nombre, la versión o la fecha para buscar. **▶ Comparar A con B** muestra lo que es distinto en B respecto a A, solo lectura. **⇄ Intercambiar** los intercambia, **🕘 Recientes** recupera una pareja anterior. Para esto no hace falta una beta.

- Si una carpeta tiene historial de Git, sus cinco últimas versiones están en la lista, **Mostrar las anteriores …** muestra más. Cuando hay una beta nueva, se coloca sola frente a la que ya conoces. Si has cambiado algo tú mismo en la carpeta, aparece como «con cambios propios». Sin Git solo existe la carpeta, y la herramienta compara archivo por archivo.
- Si A es más nuevo que B, la herramienta lo dice, pero no te detiene. Si los dos son iguales, el botón está en gris. Si no hay nada para elegir, **⚙ Indicar carpetas …** lleva a la lista.
- **📋 Resumen …** copia una versión corta en inglés, por ejemplo para Discord: qué es nuevo, qué está corregido según el estado y qué existe por ahora solo en desarrollo. Si un lado no es público, la herramienta pregunta antes.
- Los informes del repositorio de informes que nombran un lugar cambiado aparecen con su número. Cambiado no significa corregido, eso solo lo dice el estado.
- Se compara por eventos, objetos de script y claves de texto, no por líneas. Un clic muestra lo antiguo y lo nuevo.
- ¿Qué probar primero? Los eventos, los mapas y todo lo que ya tenía informes están arriba. **✅ Pasar al plan de pruebas …** los convierte en puntos del plan de pruebas, y antes eliges. Desde el estado de desarrollo no se puede, a propósito.
- **Falta texto** muestra objetos nuevos sin texto inglés o alemán. Si la fuente tiene historial de Git, un clic en la fila muestra también cuándo se cambió el archivo por última vez.
- **Afecta a** muestra arriba lo que tiene que ver con tus casos (también los archivados): quizá un error está corregido. Si hay un informe sobre ello en el repo de informes, ahí figuran su número y su título, y un doble clic lo abre. Para verlo se abre siempre la página web, y con un clic derecho también GitHub.
- ¿Partida nueva? Algunos cambios no tienen efecto en una partida en curso. En los mapas pone «Hace falta partida nueva»; en imperios predefinidos, sistemas iniciales, orígenes y eventos que solo se ejecutan al empezar, «Probablemente haga falta partida nueva». Lo segundo es una suposición. Si no pone nada, la herramienta no lo sabe. En el caso, para esto está la casilla **Necesita una partida nueva** (informe de error y «Desarrollador»). En «Informes» aparece entonces 🆕 delante del estado.
- Si Fork descarga una beta nueva, la herramienta lo anota en el registro y vuelve a leer los archivos del mod.

## 12. Plan de pruebas

**✅ Plan de pruebas**, en el área **🧪 Probar**, abre una ventana propia con los puntos que quieres comprobar en esta ronda. Puede estar en otro monitor, aunque la herramienta esté minimizada.

### Traer puntos

- **🌐 Planes de los desarrolladores …** trae los planes de pruebas abiertos de la página del repo de informes: elegir, mirar e importar. El avance y las notas se conservan si más tarde traes un plan otra vez. Un plan nunca cambia tus propios puntos, aunque se llamen igual. En cada punto pone de qué plan viene. Solo se conecta a internet cuando haces clic, solo para leer y solo a esa página, sin iniciar sesión y sin datos sobre ti ni tu PC.
- **🧪 Grupo de pruebas …** muestra quién está probando qué punto de estos planes. **✋ Yo pruebo esto** toma un punto y lo pasa a tu plan de pruebas, **↩ Devolver** lo libera. **Resultados de mi plan de pruebas** reúne lo que has marcado allí. Abajo ves exactamente lo que sale; solo **🌐 Enviar públicamente** lo envía como comentario tuyo bajo el plan. Para eso tienes que haber iniciado sesión en GitHub. No se excluye a nadie, y tras 14 días sin noticias un punto vuelve a estar libre. Si la lista está vacía, ahí pone por qué. Si un punto procede de un informe, un doble clic lo abre. Debajo de la tabla, **↗ Ver informe**, **↗ Ver plan** y **Abrir mi caso** abren lo que corresponde al punto marcado. Los desarrolladores crean un punto con **🌐 Punto para otros probadores …**, en un plan nuevo o existente. Antes se ve todo el texto. Si varias personas prueban el mismo punto, aparecen todos los nombres, y al lado cada resultado con su versión y su nota. Si los resultados difieren, es una información importante y no un error. **Aún no probado por mí** oculta lo que ya has comprobado.
- **De archivo …** lee una lista de texto: una línea por punto, `[ ] 1.2 Handel`, y debajo la descripción con sangría. Más información: [formato de la lista de texto](experte.md#formato-de-la-lista-de-texto).
- **📋 2 de 6 listas** arriba despliega tus listas: de un archivo, de un plan de los desarrolladores, de «Versiones del mod» o tus propios puntos. Un toque en la línea pone la marca, y en la tabla solo aparecen los puntos de las listas marcadas. Quitar la marca no borra nada. **Todo** y **Ninguno** las ponen o quitan todas de una vez; a partir de ocho listas hay un campo de búsqueda. Para cambiar el nombre o quitar una, haz clic derecho o usa **Lista**. Los archivos de la carpeta `testplaene` aparecen ahí solos, **📂 Abrir carpeta** te lleva a ella. Si una lista pone «nueva versión», un toque encima lee el archivo cambiado. El estado y las notas se conservan.
- **＋ Punto propio** y **✎ Editar** para escribirlos a mano. Se ordena por imperio y, dentro, por encabezado.
- **Imperio …** pone el imperio a todos los puntos que no lo tienen, también en una lista ya importada. Al importar, la pregunta sale sola, con una sugerencia sacada del texto.

### Marcar los puntos

- **✓ Sí, bien**, **– No se puede probar** y **⏳ Más tarde** saltan al siguiente punto abierto. Con **✗ No, hay error**, el punto se queda para que puedas escribir una nota.
- **✗ No, hay error** crea además un borrador, con la hora, la imagen y la partida más reciente. Es decir: en el juego pulsa Win + Shift + S, elige la zona y luego pulsa «No, hay error». El caso abierto queda como está y no se analiza nada. **↗ Abrir borrador** te lleva a él. Una imagen solo se usa una vez. Si queda una antigua en el portapapeles, quítala en el borrador con ✕.
- Con el dedo: deslizando se desplazan la lista, el texto y la nota, y tocando se elige un punto. Por eso las barras de desplazamiento son más anchas. Una pulsación larga muestra lo que hace un botón, sin activarlo.
- Las divisiones entre la lista, la descripción y la nota se pueden arrastrar; un doble clic las restablece. En una ventana ancha la tabla está a la izquierda. En una pequeña ceden primero los cuatro botones grandes y al final la parte con descripción y nota se desplaza.
- Encima del juego, la ventana solo se ve en modo ventana o sin bordes, no en pantalla completa real.
- **Reabrir todo** empieza una ronda nueva: se vacían el avance y las notas de las listas marcadas. Antes se guarda todo en `testplan_<Datum>_<Uhrzeit>.json`. Los borradores quedan como están.
- Después de cada cambio se guarda solo en `testplan.json`, junto a la herramienta. A la derecha, encima de la nota, pone cuándo fue la última vez.

### Puntos sobre casos informados

**🔗 Vincular un caso …** es para puntos que vuelven a comprobar un caso ya informado. En una lista de texto también se puede con la línea `Fall: 2026-12-25_232901` (el identificador es el nombre del archivo del caso).

- **✓ Sí, bien** anota allí una nueva prueba y el caso pasa a «el tester dice: corregido». Si varios puntos son del mismo caso, solo cuando todos están bien. El anexo queda listo (**➕ Anexo …**) y solo lo envías tú.
- **✗ No, hay error** abre «Probado de nuevo» con «El problema sigue» y tu nota, en lugar de crear un segundo caso. **Esto es otro error** crea de todos modos un borrador.
- Si cambias la respuesta, el caso recupera su estado anterior, siempre que nadie lo haya cambiado desde entonces.
- Si no hay nada vinculado pero el punto suena a un caso informado, la herramienta pregunta antes de crear el borrador. Nunca vincula sola.

## 13. Después de jugar

Si la herramienta está abierta mientras juegas, al salir de Stellaris muestra un breve resumen:

- Mensajes nuevos en `error.log`: los que no estaban en ningún registro anterior. Los marcados van al borrador y los cinco primeros tipos ya vienen marcados. La primera vez todavía no hay con qué comparar.
- La última partida y las capturas nuevas desde el inicio, del juego (F11) y de Windows. Desmarca lo que no tenga que ver.
- Si Stellaris se ha cerrado por un fallo, lo pone arriba, con fecha y hora. Con la casilla marcada, el informe de fallo va al borrador.
- ¿Merece la pena un borrador? La herramienta explica con palabras sencillas los mensajes conocidos cuando haces clic en la línea. Solo dice lo que dice el propio mensaje. Los desconocidos quedan sin explicación.
- **→ Crear borrador** lo convierte en un caso en «Informes». El caso abierto queda como está. Los mensajes que solo difieren en un valor ocupan una sola línea del borrador, con todos los valores. Debajo eliges **Un caso conjunto** o **Un caso por causa**. El botón dice cuántos borradores se crearán.

Para desactivarlo: la casilla **Mostrar tras jugar** en la ventana o **Resumen tras jugar** en **⚙ Ajustes**. En el nivel Principiante no aparece. La herramienta no cambia nada en el juego, solo mira si está en marcha.

### Registros del juego y partidas

Stellaris vacía `game.log` y `error.log` en cada inicio. Después de jugar, la herramienta guarda ambos comprimidos en la carpeta `spiellogs`, una carpeta por partida. Si no estaba en marcha, lo hace en el siguiente inicio. En **⚙ Ajustes** → **Registros del juego** puedes desactivarlo, o con **Guardar los registros también en segundo plano** activarlo también con la herramienta cerrada. Allí también importas las copias de seguridad de los scripts antiguos. Los registros se quedan en tu PC, porque contienen nombres de otros jugadores. **🎮 Partidas …** en la pestaña Errores del registro muestra para cada partida qué años jugaste y cuándo. Si cargaste una partida guardada anterior, los años descartados aparecen en línea discontinua y no cuentan en ningún sitio. Si fue solo un vistazo breve a un estado antiguo, la herramienta pregunta cuál vale.

**Copiar las partidas guardadas mientras juegas**, en los mismos ajustes, viene desactivado. Si lo activas, la herramienta copia cada nueva partida guardada en la carpeta `spielstaende` mientras juegas, con fecha y hora en el nombre. Así se conservan también los autoguardados que Stellaris sobrescribiría. Las copias ocupan espacio: una partida guardada suele tener de 5 a 15 MB.

**📈 Economía …** en la ventana de partidas muestra cómo evolucionan los imperios de los jugadores: flotas, ingresos, reservas, acuerdos comerciales y súbditos con sus tributos. Elige una partida a la izquierda y luego **▶ Evaluar**. Cada guardado es un punto: cuantos más haya, más exacto será. **Elegir partidas …** toma también archivos de otra carpeta, por ejemplo los del anfitrión. «Lo que llama la atención» da cifras, no veredictos: haz clic en una fila y debajo lees cómo puede ocurrir sin mala intención. Solo se evalúa con Stellaris cerrado.

Debajo ves cuántos segundos tardó un año de juego y a partir de cuándo tarda más. Es una pista, no una causa: las pausas y otra velocidad no figuran en el registro. Se pueden poner dos partidas una al lado de otra. Los puntos de la línea de tiempo son casos que creaste mientras jugabas, y los mensajes de `error.log` llevan la fecha del juego. **📊 Abrir en el analizador de registros** abre la partida en el navegador, con economía, guerras, clasificaciones y mapa. Esta parte es de Grinsel y no necesita Internet. La población y los imperios solo aparecen si el registro está activado en el juego: Contacts → Adv Diplomacy → Advanced country data logging options. Encima figuran los ajustes de la partida según su guardado más reciente, **⚙ Ajustes …** los muestra todos.

## 14. Ajustes

**⚙ Ajustes**, arriba a la derecha, está en todos los niveles. A la izquierda eliges la sección y todo se aplica enseguida.

- **General**: edición del mod, ortografía (**Subrayar palabras desconocidas**), resumen después de jugar e **Idioma**. La selección con bandera (alemán, inglés, finés) cambia toda la interfaz al momento (inglés = británico); la publicación del foro sigue en inglés. El registro de depuración, la evaluación de partidas y el CSV siguen en alemán. Para mejorar las traducciones: `sprachen.json` (texto alemán → `en`, `fi`) y luego reinicia la herramienta.
- **Soy** (en «General»): jugador, probador de la beta o desarrollador. Los desarrolladores tienen dos líneas más en «Carpetas», para el estado de desarrollo y para la carpeta de publicación. Ninguno es público y nada de ellos llega a un informe. Lo mismo se elige con el botón de arriba a la derecha. Solo la ves tú.
- **Apariencia**: color, forma, tamaño, daltonismo, icono y anclar a la barra de tareas. Lo que hay está en [la apariencia en detalle](experte.md#la-apariencia-en-detalle).
- **Carpetas**: mod, Stellaris, registros, partidas y versiones guardadas de Stellaris. ✓ significa encontrada. Si aparece ⚠ detrás de «Carpetas», alguna no se ha encontrado. Un clic en el mod, arriba a la izquierda en la ventana principal, abre esta sección.
- **Mensajes**: archivo, etiquetas, **Usar Discord** y con qué frecuencia mira la herramienta en el repo de informes.
- **Mantenimiento**: **🔎 Revisar configuración** muestra con ✓ y ✗ si todo funciona y dice qué falta. **🧹 Limpiar carpeta de depuración** enumera todas las carpetas con título, fecha y tamaño. «⚠ el caso ya no existe» significa que ese caso ya no está. Las que selecciones van a la papelera de reciclaje tras una confirmación. El caso abierto y `fehler.log` siempre se conservan.
  **⬆ Buscar una versión nueva …** solo está en el paquete sin instalación de Python; si no, la versión nueva la trae Fork. Antes de instalar, la herramienta guarda el estado anterior, con casos, sugerencias, plan de pruebas y ajustes, en una carpeta `_sicherung_…`. No toca las imágenes ni las partidas. Antes de hacer clic en **⬆ Instalar y reiniciar**, la ventana muestra las novedades.
  **Buscar una versión nueva una vez al día**: el paquete lo pregunta una vez, en el segundo inicio. Sin un sí, no se conecta a internet. Si hay una versión nueva, en lugar del número de versión aparece una flecha con la nueva, y un clic abre la misma ventana.
  **🧹 Limpiar copias antiguas** muestra las carpetas `_sicherung_…` con fecha y tamaño. Las que selecciones van a la papelera de reciclaje tras una confirmación; la más reciente siempre se conserva.
- **Acerca de A.R.G.U.S.**: versión e informar de un problema.

### Idioma

**Idioma** está en ⚙ Ajustes, sección General. El alemán, el inglés y el finés están completos. Si en otro idioma falta un texto, aparece en inglés. Lo que ha traducido una IA está marcado así allí. **✏ Informar de un texto erróneo …**, al lado, ayuda a mejorarlo: busca el texto, escribe el texto correcto, cópialo y envíalo tú en GitHub.

## 15. Tablas y ventanas

- Tablas: un clic en un encabezado ordena y el pequeño **▾** de al lado filtra. El clic derecho en un encabezado tiene las columnas y los anchos; el clic derecho en una línea, las opciones de copiar. Todo lo demás está en [las tablas en detalle](experte.md#las-tablas-en-detalle).
- Buscar en textos: Ctrl + F en cualquier cuadro de texto, p. ej. en las coincidencias. Enter salta al siguiente, Shift + Enter al anterior y Esc cierra. Una palabra seleccionada se toma directamente.
- Segundo monitor: todas las ventanas se vuelven a abrir donde las dejaste. **⧉** (a la derecha de las pestañas «Coincidencias» … y encima de la vista previa del informe de error) muestra el texto en una ventana propia. Allí se actualiza a la vez, y la ventana se queda aunque la herramienta esté minimizada. Allí no se puede cambiar.

### Qué significan los colores

La misma regla en todas partes. Siempre hay una palabra o un signo.

- Rojo: roto, o no se puede deshacer. Los botones para cancelar, descartar y borrar son granates.
- Naranja: aquí tienes que hacer algo. El botón más importante también es naranja.
- Verde: listo.
- Azul: se puede hacer clic o está seleccionado.
- Gris: solo información.

## 16. Registro y problemas con la herramienta

Abajo a la derecha están **🗒** (registro), **🩺** (registro de depuración), **🛠 Informar de un problema** y el número de versión. Al señalar un símbolo aparece su nombre:

- **Registro**: todos los mensajes de estado desde el inicio.
- **Registro de depuración**: lo que has manejado en la herramienta y lo que se ejecuta en segundo plano, en directo y solo para leer. «Mostrar» elige un tipo, p. ej. caso; los errores se ven siempre. Ctrl + F busca y **📂 Abrir carpeta** lleva a los archivos. Si subes por la lista, puedes seguir leyendo con calma. Las dos ventanas recuerdan su sitio y se vuelven a abrir en el siguiente inicio si estaban abiertas al salir. La opción «Error» muestra solo lo que falló en la herramienta, con los detalles. Tras un error, el botón rojo lleva directamente allí.
- **🛠 Informar de un problema** es para errores de la propia herramienta, no del mod. El antiguo informe de fallo está dentro. El botón también está en **⚙ Ajustes** y en el registro de depuración. Después de un error de la herramienta, el botón muestra «⚠». Si lo envías por el navegador, la ventana pregunta después si ha funcionado y solo vacía los campos cuando dices que sí.
  - Bastan un título y tres campos cortos. La herramienta añade por sí misma: la versión, los cierres y errores del programa, el resultado de «Revisar configuración», algunos ajustes y los últimos botones usados. El caso abierto y una imagen solo se incluyen si tú quieres.
  - La herramienta quita las claves, los inicios de sesión, tu nombre, el nombre de tu equipo, las rutas completas y las direcciones de tu red. Abajo se ve todo lo que se envía, y puedes cambiarlo.
  - **📋 Copiar** y **💾 Guardar …** son para pasarlo a otros; **🌐 Informar en GitHub …** publica el informe en el repo de la herramienta. Con la sesión de GitHub iniciada va directo, y antes ves el título y el texto. Sin sesión se abre el navegador: el título ya está allí y el informe lo pegas con Ctrl + A y Ctrl + V. No se envía nada solo.
  - **🤖 Copiar el estado para una IA …** describe como texto lo que la herramienta muestra ahora, para una IA que te ayude. Lo ves antes. No incluye casos, lo que has escrito, claves ni rutas.
  - Después de un cierre inesperado, la herramienta pregunta por ello en el siguiente inicio. Esto también pasa si Windows la cierra al apagar. Si no llega a arrancar, el informe está en `debug/startfehler.md`.

**📂 Debug**, en «Más», dentro del área «Caso», abre la carpeta con todos los pasos del caso actual. Qué hay en esa carpeta y qué anota la herramienta cuando se cuelga o se cierra está en la [parte de consulta para expertos](experte.md#la-carpeta-de-depuración).

## 17. Límites conocidos

La evaluación de partidas solo mira tu propio imperio y los planetas cuyo ID indiques, no las flotas ni los imperios de la IA uno por uno. No puede comprobar condiciones con triggers (comprobaciones) propios del mod, p. ej. `has_ancrel`, y lo dice.
