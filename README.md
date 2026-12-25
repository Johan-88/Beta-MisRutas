<p align="center"><img src="docs/img/icono.png" width="140" alt="Icono de MisRutas"></p>

<p align="center"><a href="https://t.me/ElJineteDelVientoDev"><img src="https://img.shields.io/badge/Soporte_en_Telegram-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" height="36" alt="Soporte en Telegram"></a></p>

# MisRutas · versión beta

Navegador y cuaderno de rutas para moto, en Android. Te guía con voz, busca carreteras con curvas, avisa de los radares y graba tus recorridos cuando se lo pides. Usa mapas de OpenStreetMap y puede funcionar sin conexión.

**No detecta señales de radar.** Compara tu posición con bases de datos que tú descargas o importas. Ninguna está siempre completa: respeta siempre los límites y la señalización. La normativa sobre avisadores cambia según el país.

> **Es una versión de prueba**: puede tener fallos. Si encuentras uno, di qué estabas haciendo, el modelo de móvil y su versión de Android, y añade una captura si puedes.

**Descargar:** [MisRutas.apk](MisRutas.apk) · versión 2.1.9 · 25/12/2026

<p align="center"><img src="docs/img/inicio.jpg" width="32%"> <img src="docs/img/radar.jpg" width="32%"> <img src="docs/img/curvas_ruta.jpg" width="32%"></p>

## Índice

1. [Qué hace](#qué-hace)
2. [Instalación](#instalación)
3. [Primeros pasos](#primeros-pasos)
4. [Permisos](#permisos)
5. [Pantalla de inicio](#pantalla-de-inicio)
6. [Ir a un sitio](#ir-a-un-sitio)
7. [Rutas con curvas](#rutas-con-curvas)
8. [Ruta circular](#ruta-circular)
9. [Navegar](#navegar)
10. [Ir en grupo](#ir-en-grupo)
11. [Crear una ruta a mano](#crear-una-ruta-a-mano)
12. [Grabar](#grabar)
13. [Mis rutas](#mis-rutas)
14. [Exportar a otro GPS](#exportar-a-otro-gps)
15. [Radares](#radares)
16. [Ajustes, uno por uno](#ajustes-uno-por-uno)
17. [Sin conexión](#sin-conexión)
18. [Copia de seguridad](#copia-de-seguridad)
19. [Privacidad, datos y batería](#privacidad-datos-y-batería)
20. [Limitaciones](#limitaciones)
21. [Problemas frecuentes](#problemas-frecuentes)
22. [Créditos y licencias](#créditos-y-licencias)

## Qué hace

- **Busca al escribir:** los pueblos y calles de España, y muchos números, van dentro de la app y no necesitan conexión. Los de los demás países se descargan.
- **Navega** con indicaciones en pantalla y por voz, y recalcula si te sales.
- **Busca carreteras con curvas**, en dos niveles, y evita los pueblos cuando hay otro camino.
- **Hace rutas circulares** de los kilómetros que elijas.
- **Graba tu recorrido** al pulsar **Grabar**, también con la pantalla apagada.
- **Crea y retoca rutas** sobre el mapa: por dónde pasar, qué sitios evitar, dónde cortarla y cómo volver a la salida o a casa.
- **Sigue rutas guardadas** o importadas en GPX, y te ayuda a volver a ellas si te sales.
- **Os enseña en el mapa** cuando vais en grupo, con el nombre y la distancia de cada uno.
- **Avisa de radares**, con ruta o solo conduciendo.
- **Muestra el límite de la vía** sin gastar datos. Es orientativo: [puede fallar o faltar](#límite-de-la-vía).
- **Mapa detallado o sencillo**, con las carreteras destacadas y colores de día y de noche.
- **Funciona sin conexión en toda Europa:** descargas solo lo que necesitas de [44 países](#sin-conexión).
- **Exporta GPX** en varios formatos para otros GPS.

## Instalación

Necesitas **Android 8.0 o superior**.

1. Abre [MisRutas.apk](MisRutas.apk) y pulsa el botón de descarga (**Download raw file**).
2. Abre el `.apk` en el móvil y acepta instalar apps de origen desconocido.

Ocupa unos 35 MB. Las versiones nuevas se instalan encima y conservan rutas, bases y ajustes. Si desinstalas la app, las rutas se borran: haz antes una [copia de seguridad](#copia-de-seguridad).

## Primeros pasos

1. Abre la app y acepta el permiso de ubicación.
2. En **Ajustes > Radares**, descarga o importa una base.
3. En **Ajustes > Mapas y rutas sin conexión**, descarga tu zona con wifi. Es opcional.
4. Toca **¿A dónde vamos?** y elige un destino.

## Permisos

| Permiso | Para qué sirve |
|---|---|
| Ubicación precisa, mientras se usa la app | Saber dónde estás y a qué velocidad vas. Imprescindible |
| Notificaciones | Mostrar que está grabando o navegando, con su botón para parar |
| Cámara | Leer el QR de un grupo. Es opcional |
| Batería sin restricciones | Que Android no la cierre a mitad de ruta. Lo pide la primera vez que grabas |

En **Ajustes > Permisos** se ve si falta alguno; tócalo para concederlo.

## Pantalla de inicio

<p><img src="docs/img/inicio.jpg" width="220"></p>

| Elemento | Qué hace |
|---|---|
| **¿A dónde vamos?** | Busca un destino |
| **Botón de personas** | Tu [grupo](#ir-en-grupo). En verde, si estás en uno |
| **+ / −** | Acerca o aleja el mapa |
| **Diana** | Centra el mapa en ti y quita la ruta dibujada |
| **Conducir** | Pantalla de navegación sin ruta: velocidad, límite y radares |
| **Crear** | Ruta punto a punto o circular |
| **Grabar / Parar** | Empieza y termina de grabar el recorrido |
| **Rutas** | Tus rutas guardadas |
| **Ajustes** | Todas las opciones |

- **Mantén pulsado el mapa** para ir a ese punto, guardarlo como favorito o crear una ruta desde ahí.
- **Toca un radar** para ver sus datos y [hacia dónde apunta](#en-el-mapa).

En los menús, la flecha y el botón Atrás del móvil vuelven al anterior. Tocar fuera los cierra todos.

## Ir a un sitio

<p><img src="docs/img/destino.jpg" width="220"> <img src="docs/img/buscar_pueblo.jpg" width="220"> <img src="docs/img/buscar_calle.jpg" width="220"></p>

Toca **¿A dónde vamos?** y empieza a escribir. Los resultados salen con cada letra, los más cercanos primero, con su tipo y la distancia. No hacen falta acentos ni escribir las palabras enteras.

| Qué buscas | De dónde sale | Sin conexión |
|---|---|---|
| Tus favoritos y recientes | Tu móvil | Sí |
| Pueblos, barrios, calles y números de España | La app | Sí |
| Pueblos, calles y números de otros países | Lo que [descargues](#sin-conexión) o, si no, internet | Sí, descargados |
| Hoteles, gasolineras, estaciones y otros sitios | Un servicio gratuito de internet | No |
| Coordenadas, como `41.93, 2.25` | Lo que escribes | Sí |

- **Un número:** escríbelo detrás de la calle. Si no consta, lo dice y te lleva a la calle.
- **La lupa del teclado** usa el buscador de Android. Sirve si no sale lo que buscas o si el servicio de internet no responde.
- **Mantén pulsado un resultado** para guardarlo como **Casa**, **Trabajo** u otro nombre.

Sin escribir nada tienes arriba tus favoritos, luego los últimos destinos y, debajo, la ruta circular, las rutas guardadas y el tipo de ruta. Mantén pulsado un favorito o un reciente para borrarlo.

También puedes abrir en MisRutas una ubicación compartida desde otra app.

<p><img src="docs/img/buscar_sitio.jpg" width="220"> <img src="docs/img/previa.jpg" width="220"></p>

Antes de salir se ve la ruta entera con la duración, la distancia y cuántas curvas tiene. **Guardar** la deja en Mis rutas, **Empezar** inicia la navegación y **Modificar** la abre en el editor para [retocarla](#retocar-una-ruta).

## Rutas con curvas

<p><img src="docs/img/tipo_ruta.jpg" width="220"></p>

En **Tipo de ruta** hay tres opciones:

| Opción | Qué hace |
|---|---|
| **Rápida** | El camino normal |
| **Con curvas** | Busca carreteras entretenidas que queden de camino, sin alejarse mucho |
| **Muchas curvas** | Va a por las más reviradas aunque dé bastante más rodeo |

Las dos últimas:

- **No usan autopistas.**
- **Evitan los pueblos** cuando hay otra carretera. En muchas zonas de montaña no la hay y habrá que cruzarlos.
- **Descartan** los desvíos que obligan a entrar y volver por el mismo sitio.
- Tardan más en calcularse que una ruta rápida.
- Buscan carreteras solo si entre los dos puntos hay más de 10 km en línea recta. Por debajo, eligen la más entretenida entre las alternativas normales.

**De dónde salen las curvas.** La app lleva un análisis de las carreteras asfaltadas de España: mide cuánto giran cada pocos metros y descarta lo que está dentro de un pueblo. Son unos 28.000 km de tramos con curvas y no necesitan conexión. Para los demás países de Europa, descarga sus **Curvas** en [Sin conexión](#sin-conexión).

<p><img src="docs/img/curvas_mapa.jpg" width="220"> <img src="docs/img/curvas_ruta.jpg" width="220"></p>

**Verlas en el mapa.** Activa **Ver las carreteras con curvas en el mapa** en Tipo de ruta. Al crear una ruta se ven siempre.

| Color | Curvas |
|---|---|
| 🟡 Amarillo | Moderadas |
| 🟠 Naranja | Bastantes |
| 🔴 Rojo | Muchas |
| 🟡 Amarillo claro con rayas rojas | Pocas. Solo si activas **Extremo** y acercas el mapa |

Hay que acercar un poco el mapa para que aparezcan. La línea verde discontinua es otra cosa: tramos vigilados con radar móvil.

## Ruta circular

<p><img src="docs/img/circular_opciones.jpg" width="220"> <img src="docs/img/circular.jpg" width="220"></p>

Sale de donde estás y vuelve al mismo sitio. Está en **¿A dónde vamos?** y en **Crear**.

- **Distancia:** de 20 a 400 km. Es aproximada: depende de las carreteras que haya.
- **Hacia dónde:** norte, este, sur, oeste o **Sorpréndeme**, que cambia cada vez.
- **Tipo de ruta:** con curvas, pasa por las mejores carreteras de alrededor.

Tarda un poco más en calcularse que una ruta normal.

## Navegar

<p><img src="docs/img/navegando.jpg" width="220"> <img src="docs/img/girar.jpg" width="220"> <img src="docs/img/radar.jpg" width="220"></p>

- **Panel de arriba:** el próximo giro, los metros que faltan y el siguiente. Se pone **naranja** cuando toca girar, **rojo** si te has salido y **verde** al llegar.
- **Círculo de velocidad:** en rojo si pasas del límite.
- **Señal redonda:** el [límite de la vía](#límite-de-la-vía), encima de la velocidad (al lado con el móvil en horizontal). Si no se conoce, no aparece.
- **Radar:** su icono y la distancia salen encima de la velocidad, en una sola pieza. Naranja al acercarte, roja si vas pasado. **Tócala para silenciar** ese aviso.
- **Zoom:** el mapa se acerca solo antes de cada giro y se aleja un poco al ir más rápido. Con **+ / −** lo cambias tú. Si arrastras el mapa deja de seguirte 15 segundos; el botón naranja lo centra antes.
- **Barra inferior:** hora de llegada, tiempo y distancia que faltan, voz y terminar.
- **Altavoz:** silencia las indicaciones y los radares durante esa navegación.

**Cuándo habla.** Dos veces por maniobra, sin nombres de calles (salen en el panel):

1. **Al terminar la anterior:** «En 2 kilómetros, en la rotonda, tome la salida número 2».
2. **Al acercarte:** a 100 metros hasta 55 km/h, a 250 hasta 95 km/h y a 500 por encima.

Si la siguiente ya está cerca, solo la dice una vez. Si van casi pegadas, las dice juntas.

La pantalla no se apaga. Si la apagas tú o cambias de app, la voz sigue. Al llegar, la navegación termina sola a los 20 segundos.

**En horizontal** las indicaciones, la velocidad y el zoom van a la izquierda y la llegada a la derecha, para dejar libre el centro.

<p><img src="docs/img/horizontal.jpg" width="460"></p>

**Si te sales de la ruta:**

| Qué estabas siguiendo | Qué hace |
|---|---|
| Un destino | Recalcula sola |
| Una ruta guardada | Pregunta si quieres volver al punto donde la dejaste o enlazar más adelante. Se puede fijar en [Navegación y voz](#navegación-y-voz) |

Si Android cierra la app a mitad de camino, al abrirla te ofrece **Continuar**.

### Límite de la vía

La señal **puede no acertar o no salir**. No lee las señales de la carretera: los límites los apuntan los usuarios de OpenStreetMap, y pueden faltar, estar mal o haberse quedado viejos. Tampoco conoce las obras ni los límites variables o temporales.

**Manda siempre la señal de la carretera.** Si ves un error, cualquiera puede corregirlo en [openstreetmap.org](https://www.openstreetmap.org); aquí llegará con una versión nueva de la app o, en los países que descargas, al volver a prepararlos.

## Ir en grupo

<p><img src="docs/img/grupo.jpg" width="220"> <img src="docs/img/grupo_lista.jpg" width="220"></p>

Cada uno ve a los demás en el mapa, con su nombre, la distancia y la velocidad, también mientras navega. Si alguien se queda atrás o se pierde, sabéis dónde está.

**Quien crea el grupo** necesita su propio Firebase, un servicio de Google que hace de buzón entre los móviles. Es gratis, no pide tarjeta y se prepara una sola vez, en unos 10 minutos. **Los demás no necesitan nada:** solo MisRutas y datos móviles.

1. Quien lo crea sigue la guía, en la app (**Grupo > Cómo conseguirla**) o en [Ir en grupo, paso a paso](docs/grupo.md).
2. Toca **Grupo > Crear un grupo** y enseña el QR.
3. Los demás tocan **Grupo > Entrar leyendo el QR**. A quien no esté delante, mándale la invitación por mensaje: que la copie entera y toque **Grupo > Pegar una invitación**.

- **En gris:** hace más de minuto y medio que no llega su posición, casi siempre por falta de cobertura. Se queda en el último sitio conocido.
- **Para salir:** **Grupo > Salir del grupo**, o desde la notificación. Si se te olvida, se acaba solo a las 12 horas.
- **Quien tenga el QR o la invitación puede ver dónde estáis** hasta que se acabe el grupo. Dáselo solo a quien vaya con vosotros.

## Crear una ruta a mano

<img src="docs/img/crear.jpg" width="220" align="right">

En **Crear > Punto a punto en el mapa**. Mueve el mapa hasta poner la mirilla sobre la carretera y toca el mapa, o el botón **Punto**. La ruta sigue las carreteras entre un punto y el siguiente y respeta los sentidos prohibidos.

Con la **lupa** de arriba buscas pueblos, puertos o sitios por su nombre.

| Botón | Qué hace |
|---|---|
| **Flecha** | Sale; si hay cambios, pregunta |
| **Deshacer** | Anula el último cambio |
| **Punto** | Alarga la ruta hasta la mirilla |
| **Intercalar** | Hace que pase por la mirilla, entre los puntos que ya hay |
| **Evitar** | Hace que no pase por la mirilla |
| **Tipo** | Rápida, con curvas, sin peajes… |
| **Guardar** | La guarda y te deja ponerle nombre |
| **Sitios** | Elige qué [sitios de interés](#sitios-de-interés) se ven |
| **Puntos** | [Lista de los puntos](#puntos-cortar-y-volver), con los kilómetros de cada uno |
| **Volver** | Vuelve a la salida o a casa |

<br clear="right">

### Puntos, cortar y volver

<p><img src="docs/img/puntos.jpg" width="220"> <img src="docs/img/punto.jpg" width="220"> <img src="docs/img/volver.jpg" width="220"></p>

Toca **Puntos** para ver la lista, o un punto en el mapa, y elige:

- **Cortar la ruta aquí:** quita todos los puntos que vienen después. Sirve para acortar una ruta o rehacer el final.
- **Volver desde aquí:** quita lo que viene después y vuelve a la salida o a casa.
- **Quitar este punto:** solo ese.

Con **Volver** cierras la ruta desde el último punto, **a la salida** o **a casa**. Si el tipo de ruta es con curvas, puedes elegir que la vuelta sea por lo más rápido o también con curvas. Para volver a casa, guárdala antes como favorito con el nombre **Casa**.

### Sitios de interés

<p><img src="docs/img/sitios.jpg" width="220"> <img src="docs/img/anadir.jpg" width="220"> <img src="docs/img/sitios_mapa.jpg" width="220"></p>

Al crear una ruta se ven los **puertos de montaña**. Con **Sitios** puedes activar también miradores, castillos, monasterios, cascadas, museos, playas y más. Tócalo en el mapa, o búscalo con la lupa, y elige **Añadir al final** o **Intercalar**.

- **Si hay muchos** salen como puntos de color: acerca el mapa para ver los iconos y poder tocarlos. Si lo alejas mucho, se ocultan.
- **En el mapa principal:** activa **Ver también en el mapa principal** en **Ajustes > Sitios de interés**. Navegando no salen.
- **De dónde salen:** son datos de OpenStreetMap. Los de España van dentro de la app; los de otros países se [descargan](#sin-conexión).

### Retocar una ruta

<img src="docs/img/evitar.jpg" width="220" align="right">

Sirve para cualquier ruta: una recién calculada, con **Modificar**; una guardada, con **Editar**; o una grabada, que se copia y no cambia.

- **Pasar por un sitio:** pon la mirilla encima y toca el mapa o **Intercalar**.
- **No pasar por un sitio:** pon la mirilla encima y toca **Evitar**. Sale una ✕ y la ruta busca otro camino, a más de unos 150 metros. Si no lo hay, lo dice y se queda como estaba.
- **Mover** un punto o una ✕: mantenlo pulsado y arrástralo.
- **Quitarlo:** tócalo. Ahí también puedes [cortar la ruta o volver](#puntos-cortar-y-volver).

Solo se vuelve a calcular el trozo que tocas; el resto se queda igual. En las rutas con curvas verás más puntos de los que has puesto: son los que sujetan las carreteras elegidas. Puedes moverlos o quitarlos.

<br clear="right">

## Grabar

<img src="docs/img/grabando.jpg" width="220" align="right">

Solo graba cuando tú quieres: empieza con **Grabar** y termina con **Parar**, en la app o en la notificación.

- Sigue grabando con la pantalla apagada o con otra app delante.
- **No se para sola**, tampoco en una parada larga. Acuérdate de pulsar **Parar**.
- Puedes grabar mientras navegas.

Las rutas se guardan con la fecha y la hora. Las de menos de 50 metros se descartan. Si Android cierra la app grabando, al abrirla se guarda lo que llevaba, pero no continúa sola.

<br clear="right">

## Mis rutas

<p><img src="docs/img/rutas.jpg" width="220"> <img src="docs/img/ficha.jpg" width="220"> <img src="docs/img/estadisticas.jpg" width="220"></p>

Busca por nombre o fecha y filtra entre grabadas, creadas e importadas. Arriba, el gráfico abre las **estadísticas** y el **+** importa uno o varios GPX.

A la derecha de cada ruta, **✓** la marca como hecha y **♥** como me gusta; otro toque lo quita. Las grabadas ya cuentan como hechas. Debajo de las pestañas puedes ver solo las **pendientes**, las **hechas** o las **favoritas**.

Al tocar una ruta se ven la distancia, el tiempo, la media, los metros subidos y las gráficas de altitud y velocidad. Además:

| Opción | Qué hace |
|---|---|
| **Navegar** | Te guía desde el inicio o desde el punto más cercano |
| **Ver en el mapa** | La dibuja |
| **Editar / Crear una ruta a partir de esta** | La abre en el editor |
| **Cambiar el nombre** | Vacío vuelve a mostrar la fecha |
| **Exportar o compartir** | Ver el apartado siguiente |
| **Es de otra persona / La grabé yo** | La cambia entre importadas y grabadas |
| **Unificar las de este día** | Crea una ruta con todas las grabadas ese día. Las originales se quedan |
| **Borrar** | No se puede deshacer |

Las estadísticas cuentan las grabadas y las importadas que marques como hechas.

## Exportar a otro GPS

<p><img src="docs/img/exportar.jpg" width="220"></p>

| Formato | Cuándo usarlo |
|---|---|
| **Track** | El recorrido exacto. Lo más compatible |
| **Track reducido** | 500 puntos, para GPS antiguos |
| **Ruta** | El otro GPS la recalcula y da sus propias indicaciones |
| **Track en un solo tramo** | Si la ruta tiene varios trozos y el GPS solo lee el primero |

Después puedes enviarlo a otra app o guardarlo en el teléfono.

## Radares

La app **no incluye** ninguna base. Puedes tener varias a la vez.

| Base | Cómo se añade |
|---|---|
| **Radares Open Source** | Botón de descarga. Abierta y gratuita |
| **Radares BBS** | Botón de descarga, si hay una publicada, o importando el archivo |
| **Otras** | Importar: iGO (`.csv`, `.txt`), TomTom (`.ov2`), Garmin (`.csv`), Sygic (`.rupi`), RoadPilot (`.gpx`), KML o GPX, sueltos o en `.zip` |

Importar otra vez la misma base la sustituye.

**Cuándo avisa.** Solo en modo **Conducir** o al seguir una ruta. Con ruta, avisa de los que están en tu recorrido, no de los de una calle paralela. En modo Conducir, de los que entran en el [cono](#cono-de-detección) que tienes delante.

<img src="docs/img/radares.jpg" width="220" align="right">

**Cómo avisa.** Siempre por voz:

1. **Primer aviso:** tipo y límite. «Atención, radar fijo. Límite 80». En los móviles dice «posible radar móvil», porque las bases marcan los sitios donde suele ponerse uno.
2. **Segundo aviso:** los metros que hayas elegido. «Radar a 250 metros».
3. **Exceso de velocidad**, si lo activas: «Reduce la velocidad», a partir del segundo aviso y solo si pasas del límite del radar.
4. **«Has pasado el radar»**, al dejarlo atrás. En los de tramo no lo dice.

**En las rotondas** no repite el primer aviso: recuerda cada radar hasta que lo pasas o durante 2 minutos sin tenerlo delante.

En los radares de tramo muestra tu velocidad media, si la base indica el inicio y el final. La dice cada 2 kilómetros y al salir, y avisa con «Media superada» si pasa del límite, como mucho una vez por minuto. En los tramos vigilados con radar móvil avisa al entrar.

<br clear="right">

### Usar varias bases a la vez

Las bases **se suman**: si un radar solo está en una, avisa igual. La prioridad solo cuenta cuando **el mismo radar está en varias**: avisa la primera de la lista y las demás callan, para no oírlo dos veces.

**Ejemplo**, con Radares BBS primera y Radares Open Source segunda:

| Radar | Qué pasa |
|---|---|
| Solo en Radares BBS | Avisa |
| Solo en Radares Open Source | Avisa |
| En las dos | Avisa una vez, con el tipo y el límite de Radares BBS |

- **¿Cuál pongo primera?** La más actualizada y completa de tu zona, mejor si indica el límite y hacia dónde mira cada radar.
- **Cómo cambiar el orden:** con ▲ y ▼, en **Ajustes > Radares > Avanzado > El mismo radar en varias bases**. Sale al tener dos o más.
- **Cuándo son el mismo radar:** si son del mismo tipo y están a menos de 100 metros. Se cambia ahí mismo. Si oyes dos veces el mismo, súbelo; si se calla uno que sí existe, bájalo.
- **En el mapa**, los repetidos salen pequeños y transparentes.

### En el mapa

<p><img src="docs/img/radares_mapa.jpg" width="220"> <img src="docs/img/cono.jpg" width="220"></p>

Se ven solo los iconos. **Toca uno** para ver sus datos y su **cono**: el lado por el que te ve llegar. Si es muy tenue, el sentido no está confirmado. Los que vigilan en todos los sentidos, o de los que no se sabe, no tienen cono. Toca otro radar o el mapa para quitarlo.

> Si usas también Open Radar Detector, no tengas las dos avisando a la vez: oirías cada radar dos veces.

## Ajustes, uno por uno

<p><img src="docs/img/ajustes.jpg" width="220"></p>

Los cambios se guardan solos.

### Navegación y voz

<img src="docs/img/navegacion_ajustes.jpg" width="220" align="right">

- **Si me salgo de una ruta guardada:**
  - *Preguntar:* salen dos botones y decides tú.
  - *Volver al punto:* te lleva a donde la dejaste.
  - *Más adelante:* enlaza con la ruta en un punto posterior.
  - *Nada:* solo indica a qué distancia estás.
- **Mapa:** se elige entre dos ([ejemplo](#mapa-detallado-o-sencillo)).
  - *Detallado:* el de siempre, con caminos, edificios e iconos.
  - *Sencillo:* fondos planos y [carreteras destacadas](#colores-del-mapa-sencillo), con pueblos, agua, bosque y puertos de montaña. Usa los mapas descargados, también con cobertura, así que no gasta datos. Fuera de las zonas descargadas se ve el detallado.
- **Mapa oscuro:** automático (cuando se pone el sol), siempre o nunca.
- **Voz:** ver abajo.
- **Calcular en el móvil:** no usa internet para las rutas si la zona está descargada.

<br clear="right">

#### Mapa detallado o sencillo

El mismo sitio con los dos:

<p><img src="docs/img/detallado.jpg" width="220"> <img src="docs/img/sencillo.jpg" width="220"></p>

El sencillo necesita el mapa de la zona [descargado](#sin-conexión).

#### Colores del mapa sencillo

De día y de noche, lejos y cerca. Cambia solo cuando se pone el sol, o lo fijas en **Mapa oscuro**.

<p><img src="docs/img/sencillo_dia.jpg" width="200"> <img src="docs/img/sencillo_noche.jpg" width="200"> <img src="docs/img/sencillo_dia_cerca.jpg" width="200"> <img src="docs/img/sencillo_noche_cerca.jpg" width="200"></p>

| Carretera | De día | De noche |
|---|---|---|
| Autopistas y autovías | Naranja | Naranja |
| Principales y nacionales | Amarillo | Amarillo |
| Secundarias y comarcales | Blanco con borde negro | Blanco |
| Locales | Blanco con borde más fino | Gris claro |
| Calles | Blanco con borde gris | Gris |
| Pistas y caminos, solo de cerca | Blanco, muy finas | Gris oscuro |

El bosque sale en verde, el agua en azul y los puertos de montaña en marrón (de noche, en tono arena). Encima van los colores de la app: en azul la ruta que estás creando, y de amarillo a rojo las [carreteras con curvas](#rutas-con-curvas).

#### Voz

<img src="docs/img/voz.jpg" width="220" align="right">

Una sola salida para toda la app: indicaciones y radares. Al elegir un canal suena una prueba.

| Canal | Cuándo usarlo |
|---|---|
| Multimedia (música) | Lo normal: mismo volumen que la música |
| Navegación | Como otros navegadores |
| Notificaciones | Volumen de las notificaciones |
| Alarma | Suele sonar aunque el móvil esté en silencio |
| Llamada | Volumen de llamada |
| Bluetooth manos libres | Cascos que solo reproducen llamadas |

**Retardo antes de cada frase** (0 a 5.000 milisegundos): súbelo si el casco se come el principio.

La música baja mientras suena la voz, si la otra app lo respeta.

<br clear="right">

### Tipo de ruta

- **Curvas:** rápida, con curvas o muchas curvas. Explicado en [Rutas con curvas](#rutas-con-curvas).
- **Evitar autopistas**, **evitar peajes** y **evitar pistas de tierra** (activado de fábrica).
- **Ver las carreteras con curvas en el mapa.**

Se aplica a todo lo que calcules después, también a las rutas circulares y a las que crees a mano.

### Radares

- **Avisar de radares:** el interruptor general.
- **Distancia de aviso:** de 100 a 3.000 metros, 500 de fábrica. La misma para todos.
- **Cono de detección:** lo ancho que mira por delante. Ver [más abajo](#cono-de-detección).
- **Segundo aviso:** de 50 a 1.000 metros, 250 de fábrica.
- **Aviso de exceso de velocidad:** apagado de fábrica. Necesita que la base traiga el límite del radar.
- **Margen sobre el límite** (0 a 30): los km/h de más que te deja antes de avisar del exceso. Con 7, un límite de 50 avisa al pasar de 57. Por encima de 100 es un tanto por ciento: 120 avisa al pasar de 128. De fábrica, 0.
- **Silenciar si vas bien de velocidad:** por debajo del límite, el radar solo se ve en pantalla. Apagado de fábrica.
- **Silenciar en llamadas:** mientras hablas por teléfono callan los radares; las indicaciones de la ruta siguen. Apagado de fábrica.
- **Qué radares avisan:** un interruptor por tipo, igual para todas las bases.

| Tipo | Incluye |
|---|---|
| Radares fijos | Fijos, de velocidad variable y de túnel |
| Radares móviles | Móviles, posibles móviles, láser y tramos vigilados con radar móvil |
| Radares de tramo | Inicio y final |
| Semáforos con cámara | |
| STOP y línea continua | |
| Cámaras de cinturón y móvil | |

Las zonas de residentes y de bajas emisiones, los puntos negros, los tramos de accidentes, los controles de alcoholemia, los paneles informativos y los radares dudosos o sin clasificar no se cargan aunque vengan en la base.

- **Bases:** el interruptor activa o desactiva cada una. Tócala para actualizarla o borrarla.
- **Descargar** e **Importar otras bases de datos:** añaden bases.

#### Cono de detección

<p><img src="docs/img/radares_cono.jpg" width="220"> <img src="docs/img/conducir.jpg" width="220"></p>

- **Ancho:** de 10° a 45° a cada lado, 25° de fábrica. El dibujo cambia al mover la barra: en rojo, los radares que avisarían.
- **Más estrecho,** menos avisos de carreteras cercanas; en las curvas puede avisar más tarde. **Al máximo,** avisa de todo lo que tienes por delante.
- **Mostrar el cono en el mapa:** se ve en modo Conducir. Si lo apagas, sigue funcionando.

Siguiendo una ruta no se usa ni se dibuja: avisan los radares que hay en ella.

#### Avanzado

<img src="docs/img/avanzado.jpg" width="220" align="right">

- **Ver los radares en el mapa.** No afecta a los avisos. El borde es verde en los móviles y rojo en el resto.
- **Mostrar la señal con el [límite de la vía](#límite-de-la-vía).**
- **Decir «Has pasado el radar».**
- **Repetir el segundo aviso** hasta pasar el radar, diciendo los metros que quedan, y cada cuántos segundos.
- **Repetir el aviso de exceso** mientras vayas pasado, y cada cuántos segundos.
- **El mismo radar en varias bases:** avisar solo una vez, a menos de cuántos metros se consideran el mismo y qué base tiene prioridad. Con un ejemplo en [Usar varias bases a la vez](#usar-varias-bases-a-la-vez).

<br clear="right">

## Sin conexión

<p><img src="docs/img/sin_conexion.jpg" width="220"> <img src="docs/img/descargas_paises.jpg" width="220"> <img src="docs/img/descargas_regiones.jpg" width="220"> <img src="docs/img/descargas_todo.jpg" width="220"></p>

En **Ajustes > Mapas y rutas sin conexión** eliges primero qué quieres y después el país. Los países grandes van también por regiones.

| Descarga | Para qué sirve | España |
|---|---|---|
| **Mapas** | Ver el mapa sin cobertura y usar el [sencillo](#colores-del-mapa-sencillo) | Se descarga |
| **Rutas** | Calcular rutas sin cobertura. Van por cuadrados grandes, que comparten los países vecinos | Se descarga |
| **Direcciones** | Buscar pueblos y calles | En la app |
| **Números** | Los números de esas calles | En la app |
| **Curvas** | Ver las carreteras con curvas y calcular rutas que pasen por ellas | En la app |
| **Límites de velocidad** | La señal del límite al navegar | En la app |
| **Sitios de interés** | Puertos, miradores, castillos… | En la app |

- **Para navegar sin cobertura** hacen falta **Mapas** y **Rutas** de tu zona. Al descargar un mapa te ofrece también sus rutas.
- **Todo lo de un país** lo baja todo de una vez.
- **Ocupan** poco, menos los mapas y las rutas: casi todos los mapas están por debajo de 600 MB, aunque los de Noruega, Polonia e Inglaterra pasan de 1 GB. Cada cuadrado de rutas, hasta 255 MB. Se ve el tamaño antes de descargar; mejor con wifi.
- **Para actualizar o borrar** una descarga, vuelve a tocarla.

**Países:** España, Albania, Alemania, Andorra, Austria, Bélgica, Bielorrusia, Bosnia y Herzegovina, Bulgaria, Chipre, Croacia, Dinamarca, Eslovaquia, Eslovenia, Estonia, Finlandia, Francia, Grecia, Hungría, Irlanda, Islandia, Italia, Kosovo, Letonia, Liechtenstein, Lituania, Luxemburgo, Macedonia del Norte, Malta, Moldavia, Mónaco, Montenegro, Noruega, Países Bajos, Polonia, Portugal, Reino Unido, República Checa, Rumanía, Serbia, Suecia, Suiza, Turquía y Ucrania. ¿Falta el tuyo? Toca **Pide tu país aquí**.

Las ciudades se pueden buscar también en español: Múnich, Florencia, Atenas, Varsovia…

Al perder la cobertura cambia sola al mapa descargado. Los radares y todo lo que tengas en la app o descargado funcionan siempre sin conexión. Los hoteles, gasolineras y demás sitios sí la necesitan. Con internet, el mapa, el buscador y las rutas funcionan en todas partes sin descargar nada.

## Copia de seguridad

<p><img src="docs/img/copia.jpg" width="220"></p>

- **Guardar una copia:** mete todas las rutas y los favoritos en un `.zip`. Guárdalo en Drive o en el ordenador.
- **Recuperar una copia:** añade las que falten y no borra ninguna.

No incluye las bases de radares.

## Privacidad, datos y batería

- **No hay cuentas, publicidad ni estadísticas de uso.** Las rutas se guardan en tu móvil.
- **Las rutas con conexión** se piden a un servidor público de OpenStreetMap, que recibe la salida, el destino y los puntos de paso. Para evitarlo, descarga tu zona y activa **Calcular en el móvil**.
- **El mapa con conexión** baja las imágenes de los servidores de OpenStreetMap, que saben qué zona miras.
- **El buscador**, con conexión, envía lo que escribes y tu posición aproximada (a un kilómetro) a [Photon](https://photon.komoot.io), un servicio gratuito y de código abierto. La lupa del teclado usa el servicio del propio Android. Sin conexión no se envía nada.
- **En un grupo** se comparten tu nombre, posición y velocidad con sus miembros. Van cifrados al Firebase de quien lo creó, y la clave está en el QR: Google no puede leerlos. Se guarda solo la última posición.
- **Las descargas** vienen de GitHub, [mapsforge](https://download.mapsforge.org) y [BRouter](https://brouter.de), que saben qué archivo bajas.
- **Radares y límites** se consultan en el móvil, sin enviar tu posición.
- **Batería:** si no grabas ni navegas, no queda nada en marcha al salir de la app. Grabando o navegando el GPS está siempre encendido; en trayectos largos, carga el móvil.

## Limitaciones

- Las curvas, los límites de la vía y los sitios de interés cubren Europa. Fuera de España hay que [descargarlos](#sin-conexión).
- No todas las calles tienen números, y puede faltar alguna. Depende mucho del país.
- Un tramo con muchas curvas no garantiza buen asfalto, vistas ni poco tráfico.
- El servidor de rutas es gratuito y a veces va lento o no responde.
- Los límites de la vía son orientativos: dependen de lo que hayan apuntado los usuarios de OpenStreetMap.
- Los datos de OpenStreetMap pueden estar incompletos: puede haber obras, cortes o prohibiciones que no aparezcan.

## Problemas frecuentes

| Qué pasa | Qué hacer |
|---|---|
| Se corta la grabación o la navegación | Entra en **Ajustes > Permisos** y quita las restricciones de batería |
| Se me olvidó pulsar **Parar** | Páralo al darte cuenta: parado no se añaden puntos, así que la ruta no crece |
| El límite de velocidad está mal o no sale | Es orientativo. Mira [Límite de la vía](#límite-de-la-vía) |
| El mapa sencillo no se ve | Descarga el mapa de esa zona |
| No avisa de radares | Entra en **Conducir** o sigue una ruta. Comprueba que hay una base, que está activada y que ese tipo también |
| Avisa dos veces | Apaga Open Radar Detector mientras uses MisRutas |
| No se oye en el casco | Prueba otro canal en **Navegación y voz > Voz**, como Bluetooth manos libres |
| Se corta el principio de la voz | Sube el retardo |
| No hay voz | Instala la voz en español en los ajustes de texto a voz del móvil |
| No encuentro una dirección | Prueba solo con la calle y el pueblo, o toca la lupa del teclado |
| No veo a alguien del grupo | Comprueba que tiene datos y ubicación, y que no ha salido. Para lo demás, mira la [guía](docs/grupo.md#si-no-funciona) |
| No calcula la ruta | Revisa la conexión o descarga la zona |
| Da demasiado rodeo | Cambia **Muchas curvas** por **Con curvas** |
| No salen las carreteras con curvas | Acerca más el mapa |

## Créditos y licencias

- **Mapas, carreteras, curvas, límites y zonas urbanas:** © colaboradores de [OpenStreetMap](https://www.openstreetmap.org/copyright), ODbL.
- **Cálculo de rutas:** [Valhalla](https://github.com/valhalla/valhalla) en el servidor de FOSSGIS y [BRouter](https://github.com/abrensch/brouter) (MIT) en el móvil.
- **Buscador:** datos de OpenStreetMap y, con conexión, [Photon](https://github.com/komoot/photon) de komoot.
- **Mapas sin conexión:** [mapsforge](https://github.com/mapsforge/mapsforge). **Visor:** [osmdroid](https://github.com/osmdroid/osmdroid).
- **Radares Open Source:** [GeiserX/radares-anunciados-ha](https://github.com/GeiserX/radares-anunciados-ha) y sus fuentes, ODbL 1.0.
- **Radares BBS:** [laradiobbs.net](https://laradiobbs.net).
- **Tramos de Cataluña:** Servei Català de Trànsit y CartoCiudad, CC BY 4.0 scne.es. **Lugares:** GeoNames, CC BY 4.0.
