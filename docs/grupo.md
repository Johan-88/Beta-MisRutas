# Ir en grupo y veros en el mapa

Cada uno del grupo ve a los demás en el mapa, con su nombre, a qué distancia están y hace cuánto se actualizó. Si alguien se pierde, sabéis dónde está.

## Lo que hace falta

- **Uno del grupo** con su propio Firebase puesto en MisRutas. Es quien crea el grupo.
- **Los demás**, solo MisRutas. No necesitan Firebase ni ninguna cuenta.
- Datos móviles y el permiso de ubicación.

Firebase es un servicio de Google. Aquí hace de buzón: cada móvil deja su posición y recoge la de los demás. Es gratis y no pide tarjeta.

## Preparar tu Firebase

Se hace una sola vez y lleva unos 10 minutos. Es más cómodo en un ordenador. La misma guía está dentro de la app: **Grupo → Cómo conseguirla**.

### 1. Crea el proyecto

1. Entra en [console.firebase.google.com](https://console.firebase.google.com/) con tu cuenta de Google.
2. Pulsa **Crear un proyecto** y ponle un nombre, por ejemplo, `rutas-marc`.
3. Si te ofrece Gemini o Google Analytics, desactívalos. No hacen falta.

### 2. Crea la base de datos

1. En el menú de la izquierda, abre **Bases de datos y almacenamiento** y elige **Realtime Database**. En algunas cuentas está dentro de **Compilación**.
2. Pulsa **Crear base de datos**.
3. Como ubicación, elige **Bélgica (europe-west1)**.
4. Elige **Modo bloqueado** y termina.

> No la confundas con **Firestore**: es otra base de datos y no sirve para esto.

### 3. Pega las reglas

Impiden que un extraño vea o llene tu base de datos.

1. Abre la pestaña **Reglas**.
2. Borra todo lo que haya y pega esto. En la app hay un botón para copiarlo:

```json
{
  "rules": {
    "grupos": {
      "$grupo": {
        ".read": "$grupo.length == 32",
        "$persona": {
          ".write": "$grupo.length == 32 && $persona.length == 16",
          ".validate": "newData.hasChildren(['d', 't'])",
          "d": { ".validate": "newData.isString() && newData.val().length < 700" },
          "t": { ".validate": "newData.val() == now" },
          "$otro": { ".validate": false }
        }
      }
    }
  }
}
```

3. Pulsa **Publicar**.

### 4. Copia la dirección

Vuelve a la pestaña **Datos**. Encima de los datos hay una dirección parecida a esta:

`https://rutas-marc-default-rtdb.europe-west1.firebasedatabase.app`

Cópiala con el botón que tiene al lado.

### 5. Ponla en MisRutas

1. Pulsa el botón **Grupo** del mapa, o entra en **Ajustes → Grupo**.
2. Abre **Dirección de tu Firebase** y pégala.
3. Pulsa **Comprobar y guardar**. Si algo está mal, te dice qué es.

## Crear un grupo

1. **Grupo → Crear un grupo.** La primera vez te pide tu nombre.
2. Enseña el QR a los demás. También puedes usar **Mandar la invitación** por mensaje.

## Entrar en un grupo

- **Con el QR:** Grupo → **Entrar leyendo el QR**.
- **Con un mensaje:** cópialo entero y, en la app, Grupo → **Pegar una invitación**.

Antes de compartir tu posición, la app siempre te pregunta.

## Durante la ruta

- Cada uno sale en el mapa con un color y su nombre, también mientras navegas.
- En **Grupo** está la lista, con la distancia, la velocidad y hace cuánto se actualizó. Toca a alguien para verlo en el mapa.
- **En gris:** hace más de minuto y medio que no llega nada nuevo de esa persona. Se queda en el último sitio conocido. Lo normal es que no tenga cobertura.
- Funciona con la pantalla apagada. Para que Android no lo corte, revisa **Ajustes → Permisos**.

## Salir

**Grupo → Salir del grupo**, o desde la notificación. Se borra tu posición. Si no lo haces, el grupo se acaba solo a las 12 horas.

## Privacidad

- Tu posición solo se comparte mientras estás en un grupo.
- Va cifrada y la clave solo está en el QR: sin él, no la puede leer ni Google.
- **Quien tenga el QR o la invitación puede ver dónde estáis** hasta que se acabe el grupo. Dáselo solo a quien vaya con vosotros.

## Si no funciona

| Lo que dice la app | Qué hacer |
|---|---|
| Le faltan las reglas | Repite el paso 3 y no olvides pulsar **Publicar** |
| Está abierta a cualquiera | Elegiste el modo de prueba. Pega las reglas del paso 3 |
| No existe | La dirección está mal copiada. Repite el paso 4 |
| No contesta | Mira si tienes conexión y si la dirección está bien |
| Ha llegado a su límite gratuito | Es difícil llegar. Espera al mes siguiente o usad el Firebase de otro |
| Alguien no sale en el mapa | Le falta señal de GPS o el permiso de ubicación |
