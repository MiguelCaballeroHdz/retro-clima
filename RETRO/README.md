# Retro Clima

Colección **pública** de esferas digitales retro para Honor Band 6/7/8/9/10,
Huawei Band 6/7/8/9/10 y Huawei Watch Fit mini. El reloj tiene un cielo que
cambia según el clima del teléfono: sol, nubes, lluvia, luna, luna con nubes,
nieve o tormenta.

> **Retro Clima es un diseño original.** Todo el arte se dibuja por código.
> No contiene imágenes, personajes, logotipos ni recursos de terceros.
> No está afiliado a Honor, Huawei ni a ningún fabricante de relojes.

- **Versión final:** 2.1.0 · **Estado:** FINALIZADO
- **Formato:** `.hwt`, pantalla `HWHD07`, 194×368 px, versión de formato 2.1
- **AOD:** no
- **Animación:** no
- **Instalación:** manual con Gadgetbridge

## Índice

1. [Qué es](#1-qué-es)
2. [Las ocho variantes](#2-las-ocho-variantes)
3. [Compatibilidad](#3-compatibilidad)
4. [Instalación manual](#4-instalación-manual)
5. [Cómo funciona la esfera](#5-cómo-funciona-la-esfera)
6. [Cómo la hicimos, de la Spec 0 a la 2.1.0](#6-cómo-la-hicimos-de-la-spec-0-a-la-210)
7. [Verificación y calidad](#7-verificación-y-calidad)
8. [Copyright, marcas y originalidad](#8-copyright-marcas-y-originalidad)
9. [Estructura del repositorio](#9-estructura-del-repositorio)
10. [Reconstruir las esferas](#10-reconstruir-las-esferas)
11. [Créditos y uso](#11-créditos-y-uso)

## 1. Qué es

Retro Clima nació de una idea sencilla: un reloj digital de los ochenta, con
dígitos grandes, fecha, temperatura, pasos y batería, y una ventana arriba con
un cielo que cambia cuando cambia el clima. El nombre es **Retro Clima** porque
el estilo es retro y el cielo es el protagonista; no se usa ninguna marca de
relojes en el nombre ni en el arte.

La colección tiene dos familias:

- **Negro neón:** fondo casi negro, dígitos con degradado y borde luminoso.
  Siete colores: verde, azul, rojo, rosa, morado, cyan y amarillo.
- **LCD invertida:** fondo verde grisáceo, dígitos negros, segmentos apagados
  detrás del reloj y bisel negro. Es la variante favorita del autor.

Las esferas son estáticas: no hay lluvia cayendo, nubes moviéndose, GIF ni
secuencias. El cielo cambia de imagen cuando el teléfono reporta otro clima.
No hay AOD.

## 2. Las ocho variantes

| Carpeta | Título en el instalador | Estilo |
|---|---|---|
| `ESFERAS/01-VERDE` | Retro Clima Verde | Negro neón verde |
| `ESFERAS/02-AZUL` | Retro Clima Azul | Negro neón azul |
| `ESFERAS/03-ROJO` | Retro Clima Rojo | Negro neón rojo |
| `ESFERAS/04-ROSA` | Retro Clima Rosa | Negro neón rosa |
| `ESFERAS/05-MORADO` | Retro Clima Morado | Negro neón morado |
| `ESFERAS/06-CYAN` | Retro Clima Cyan | Negro neón cyan |
| `ESFERAS/07-AMARILLO` | Retro Clima Amarillo | Negro neón amarillo |
| `ESFERAS/08-LCD` | Retro Clima LCD | LCD invertida |

Cada carpeta trae:

- `<nombre>.hwt` — el archivo que se instala.
- `VISTA_DIA.png` — vista previa con sol.
- `VISTA_NOCHE.png` — vista previa con luna.
- `VISTA_LLUVIA.png` — vista previa con lluvia.
- `LEEME.txt` — compatibilidad e instalación.

La tira completa está en `ESFERAS/00-PALETA.png`:

![Las ocho variantes de Retro Clima](ESFERAS/00-PALETA.png)

Ejemplo de la verde y de la LCD:

| Verde, día | Verde, noche | LCD, día |
|---|---|---|
| ![](ESFERAS/01-VERDE/VISTA_DIA.png) | ![](ESFERAS/01-VERDE/VISTA_NOCHE.png) | ![](ESFERAS/08-LCD/VISTA_DIA.png) |

Los tamaños, hashes y una tabla de instalación rápida están en
[`ESFERAS/INDICE.md`](ESFERAS/INDICE.md).

## 3. Compatibilidad

| Dispositivo | ¿Sirve? |
|---|---|
| Honor Band 6, 7, 8, 9, 10 | **Sí** |
| Huawei Band 6, 7, 8, 9, 10 | **Sí** |
| Huawei Watch Fit mini | **Sí** |
| Honor / Huawei Band 11 | **No** (286×482) |
| Xiaomi, Amazfit, Samsung | **No** (usan otro formato) |

- Formato `.hwt`, pantalla `HWHD07`, 194×368 px, versión **2.1.0**.
- **Sin AOD** y **sin animación**.
- El AOD v2.2 solo existe en Band 8/9/10; estas esferas no lo usan.
- No sirven para Band 11 ni para marcas con formato propio.

Honor, Huawei y Watch Fit son marcas de sus respectivos titulares. Se usan
solo para indicar compatibilidad; este proyecto no está afiliado ni
patrocinado por ellos.

## 4. Instalación manual

1. Copia el `.hwt` al teléfono.
2. Ábrelo con **Gadgetbridge** (Instalador de FW/App o "Install firmware/app").
3. Comprueba el título y la versión, y pulsa **Instalar**.
4. Mantén la band despierta, cerca y conectada a Gadgetbridge.
5. Si sale "Ningún dispositivo conectado", conecta primero la band en
   Gadgetbridge y vuelve a abrir el archivo.
6. Si Huawei Health te quita el Bluetooth, ciérrala un momento y reintenta.
7. Para cambiar de color o volver a otra esfera, instala otro `.hwt`.

**No extraigas el `.hwt`.** Por dentro es un ZIP, así que el explorador de
archivos puede ofrecer "Extraer aquí", pero la esfera se instala tal cual.
Si "Abrir" no ofrece Gadgetbridge, usa "Abrir con" y elige Gadgetbridge, o
entra a Gadgetbridge → Instalador de FW/App y busca el archivo.

## 5. Cómo funciona la esfera

### 5.1 El contenedor `.hwt`

Un `.hwt` es un ZIP con dos partes principales:

```
<nombre>.hwt
├─ com.huawei.watchface   contenedor binario: cabecera + protobuf + FAT + imágenes
├─ description.xml       título, autor, pantalla, versión y compatibilidad
└─ preview/
   ├─ cover.jpg           portada 506×960
   └─ icon_small.jpg      icono 206×390
```

El contenedor `com.huawei.watchface` tiene:

```
<header BBHHHII><layout protobuf><FAT><body>
body = "UUUU\x01\x00\x00\x01" + bloques de imagen
bloque = "45 23 88 88" + u16 ancho + u16 alto + BGRA/RLE
```

La cabecera declara la versión 2, las longitudes de protobuf, FAT y cuerpo.
La FAT guarda el offset y el tamaño de cada recurso. Las imágenes van en BGRA
y se comprimen con un RLE propio del formato.

### 5.2 Los cuatro elementos

La Band 6 solo honra cuatro elementos, igual que las esferas de fábrica. Todo
lo demás se ignora.

| Elemento | Contenido |
|---|---|
| 0 | Fondo estático: marco, etiquetas, iconos, guías y segmentos fantasma |
| 1 | Hora, segundos y **selección del clima** |
| 2 | Fecha: día de la semana, decenas/unidades de día y mes |
| 3 | Temperatura nativa + pasos + batería |

La temperatura y los valores viven en el elemento 3 para que el firmware no
pierda capas. Los pasos y la batería usan contenedores independientes.

### 5.3 Recursos y tipos de dato

| Rango | Cantidad | Contenido |
|---|---|---|
| `001` | 1 | Miniatura 126×238 para el selector |
| `002` | 1 | Píxel transparente 1×1 |
| `003` | 1 | Fondo 194×368 |
| `004–010` | 7 | Cielos: sol, nubes, lluvia, luna, luna+nubes, nieve, tormenta |
| `011–020` | 10 | Dígitos del reloj 0–9 |
| `021–030` | 10 | Segundos 0–9 |
| `031–037` | 7 | Días LUN–DOM |
| `038–049` | 12 | Meses ENE–DIC |
| `050–053` | 4 | Decenas de día 0–3 |
| `054–063` | 10 | Unidades de día 0–9 |
| `064–073` | 10 | Pasos 0–9 |
| `074–083` | 10 | Batería 0–9 |

Total: **83 recursos**.

| Dato | Capa | `valueType` |
|---|---|---|
| Clima | `selected` | 53 |
| Hora (4 dígitos) | `selected` | 59, 60, 61, 62 |
| Segundos (2 dígitos) | `selected` | 63, 64 |
| Día de la semana | `selected` | 52 |
| Decenas de día | `selected` | 70 |
| Unidades de día | `selected` | 71 |
| Mes | `selected` | 51 |
| Pasos | `combined` | 0 |
| Batería | `combined` | 9 |
| Temperatura | `text` | 164 |

La temperatura usa texto nativo (fuente 7, tamaño 4, alineación centrada).
Pasos y batería usan contenedores 10 y 17.

### 5.4 El cielo y el clima

El teléfono manda un código de clima. La esfera elige una imagen completa de
194×368 para ese estado. El texto de la condición y el pie se hornean en cada
imagen, así que siempre coinciden con el dibujo.

```
WEATHER_MAP = [0, 0, 3, 1, 1, 2, 6, 5, 1, 1, 1]
```

| Código del teléfono | Cielo que se dibuja |
|---|---|
| 0 desconocido | Sol |
| 1 despejado de día | Sol |
| 2 despejado de noche | Luna |
| 3 sol con nubes | Nubes |
| 4 nublado | Nubes |
| 5 lluvia | Lluvia |
| 6 tormenta | Tormenta |
| 7 nieve | Nieve |
| 8 calima | Nubes |
| 9 niebla | Nubes |
| 10 cubierto | Nubes |

Estados incluidos: **sol, nubes, lluvia, luna, luna con nubes, nieve y
tormenta**. Los cinco primeros son los pedidos; nieve y tormenta son extra.

**Límite importante:** el formato de la Band 6 no tiene un código de teléfono
para "noche nublada". El dibujo de luna con nubes existe como recurso, pero
puede no aparecer nunca en la práctica. Se deja preparado para una versión
futura o para una selección manual. Lo mismo pasa con noche lluviosa: el
teléfono no la distingue.

No hay lluvia cayendo ni nubes moviéndose. Las gotas, los copos y las nubes
son dibujos fijos. El cielo cambia de estado cuando cambia el clima, no por
animación.

### 5.5 Geometría

| Elemento | Rectángulo / posición |
|---|---|
| Lienzo | `0, 0, 194, 368` |
| Marco | `6, 6, 188, 362`, radio 26 |
| Ventana del cielo | `12, 12, 182, 146`, radio 16 |
| Reloj 7 segmentos | celdas de 36×62, arriba en `y=152` |
| Dígitos del reloj | `x = 16, 54, 104, 142` |
| Dos puntos | bloque de 12×56 en `x=97`, `y=156` |
| Segundos | celdas de 12×16, derecha en `x=178`, `y=216` |
| Fecha | `y=236`, grupo centrado |
| Temperatura | `24, 252, 56, 34` |
| Condición | `84, 262`, escala 2 |
| Etiquetas PASOS/BAT | `y=292` |
| Valores PASOS/BAT | `y=310` |
| Pie | `y=344`, escala 1 |

El grupo de fecha se centra: ancho total 106 px, desde `x=44`.

### 5.6 Estilo neón frente a LCD

**Negro neón**

- Fondo `#040506`.
- Marco, dígitos, etiquetas y cielo en el color de la variante.
- Dígitos de siete segmentos con degradado vertical y un resplandor suave.
- Nubes teñidas con el color de la variante; sol cálido, luna crema.
- Sin segmentos fantasma: el neón se ve limpio.

**LCD invertida**

- Fondo verde grisáceo con degradado vertical (`#C4D0B6` a `#A6B599`).
- Dígitos y textos en tinta casi negra (`#1B2118`).
- Segmentos apagados ("fantasma") detrás del reloj, como un LCD clásico.
- Bisel negro alrededor del módulo verde.
- Sol, nubes y luna en tonos oscuros para que se lean sobre el fondo claro.

## 6. Cómo la hicimos, de la Spec 0 a la 2.1.0

### Spec 0 — La idea (30 nov 2026)

El encargo original: un reloj digital retro, limpio, con un cielo arriba que
cambia según el clima. El nombre de trabajo fue **Retro Clima**; no se usaría
ninguna marca de relojes en el nombre público. Se cerraron dos diseños:

- negro neón en siete colores;
- LCD invertida, que quedó como la favorita.

También se decidió que la colección sería pública y gratuita, con instalación
manual por Gadgetbridge, y que cualquier colección privada quedaría fuera de
esta carpeta y de cualquier repo público.

### Spec 1 — Formato y límites

Se verificó el formato real de la Band 6 contra esferas de muestra:

- `.hwt` con pantalla `HWHD07`, 194×368, versión de formato 2.1.
- Solo cuatro elementos: fondo, hora, fecha y datos.
- El clima se controla con `Selected Res` (`valueType 53`), una imagen por
  condición.
- Los códigos de clima del teléfono son 11; no hay código de "noche nublada".
- No hay AOD ni animación en este formato.
- La compatibilidad es Band 6–10 y Watch Fit mini; no Band 11, Xiaomi,
  Amazfit ni Samsung.
- El AOD v2.2 solo aplica a Band 8/9/10 y no se usaría.

Con esto quedaron fijados los límites: 7 estados de cielo (5 pedidos + nieve y
tormenta), arte estático y una imagen por estado.

### Spec 2 — Lenguaje visual

Se definió la retícula de 194×368 y el reparto de espacios:

- ventana de cielo arriba, con esquinas redondeadas y colinas;
- reloj de siete segmentos con segundos;
- fecha centrada en español;
- temperatura + condición;
- pasos y batería en dos columnas;
- microtexto y pie.

Se eligieron las paletas: siete acentos neón sobre negro y una paleta LCD
verde grisáceo con tinta negra. Los dígitos usan un degradado vertical; la LCD
usa tinta sólida y segmentos fantasma.

### Spec 3 — El renderer

Se escribió `tools/retroclima.py`, que dibuja todo con Pillow:

- fondo, marco, guías, iconos y etiquetas;
- dígitos de siete segmentos con supersampling 4× y resplandor opcional;
- fuente de píxeles 5×7 dibujada a mano (`tools/pixelfont.py`);
- cielo: sol, nubes, luna, luna con nubes, lluvia, nieve y tormenta;
- colinas, estrellas y recorte redondeado de la ventana;
- vistas previas de día, noche y lluvia para cada variante.

No se importó ninguna imagen externa. Todo son formas, líneas y sprites
generados en memoria.

### Spec 4 — Empaquetado

Se escribió `tools/hwtpack.py`, un escritor mínimo del contenedor:

- protobuf de los cuatro elementos;
- 83 recursos en el orden correcto;
- mapa de clima de 11 posiciones a 7 estados;
- tipos de dato para hora, segundos, fecha, pasos, batería y temperatura;
- ZIP con `description.xml`, portada y miniaturas;
- autotest de cabecera, FAT, marcadores, tamaños y píxeles.

La versión visible se fijó en **2.1.0** para no confundirla con las esferas
privadas, que usan otra numeración.

### Spec 5 — Verificación

Se añadió `tools/verify_retroclima.py`, un verificador independiente que:

- abre el ZIP y lee `description.xml`;
- comprueba pantalla, versión y texto de compatibilidad;
- parsea la cabecera y el protobuf;
- exige 4 elementos y 83 recursos;
- revisa el mapa de clima;
- comprueba marcadores, tamaños y recuento de píxeles de cada imagen.

Las ocho variantes pasaron la verificación. Los hashes SHA-256 están en
`ESFERAS/INDICE.md`.

### Spec 6 — Publicación y organización

Se creó el repositorio público `retro-clima`, separado de la colección
privada. Se añadieron:

- `README.md` (este documento);
- `SPEC.md` (especificación técnica);
- `LICENCIA.md` (uso y créditos);
- `ESFERAS/INDICE.md` (tabla de archivos y hashes);
- `tools/` (renderer, empaquetador, fuente y verificador).

Las esferas se copiaron al teléfono en `Download/RETRO-CLIMA/` y
`Download/PROBAR-RETRO-CLIMA/` para instalarlas a mano con Gadgetbridge.

### Versión final 2.1.0 (5 dic 2026)

| Dato | Valor |
|---|---|
| Variantes | 8 (7 neón + 1 LCD) |
| Recursos por esfera | 83 |
| Tamaño | 144–189 KB por `.hwt` |
| Formato | `.hwt` HWHD07, 194×368, v2.1 |
| AOD / animación | No / No |
| Verificación | 8/8 |
| Instalación | Gadgetbridge manual |

### Línea de tiempo

| Fecha | Hito |
|---|---|
| 30 nov 2026 | Idea, nombre, 7 colores + LCD, 5 estados |
| 1–4 dic 2026 | Formato, límites, geometría y paletas |
| 5 dic 2026 | Renderer, empaquetado, verificación y publicación 2.1.0 |

### Decisiones clave

| Decisión | Resultado |
|---|---|
| Nombre público | Retro Clima |
| Marca de relojes en el nombre/arte | Ninguna |
| Diseños | 7 neón + 1 LCD |
| Estados | 7 (5 pedidos + nieve y tormenta) |
| Luna con nubes | Arte incluido; el teléfono no tiene código para noche nublada |
| Animación | Ninguna: arte estático |
| AOD | Ninguno |
| Versión | 2.1.0 |
| Distribución | GitHub + Gadgetbridge manual |
| Colección privada | Fuera de esta carpeta y del repo público |

## 7. Verificación y calidad

Cada `.hwt` se autoverifica al construirse y luego pasa por el verificador
independiente. La comprobación cubre:

- cabecera y banderas;
- longitudes de protobuf, FAT y cuerpo;
- marcador `UUUU...`;
- número de recursos y offsets;
- marcador y tamaño de cada bloque;
- recuento de píxeles de cada imagen;
- que el layout no referencie la miniatura `001`;
- título, pantalla, versión y compatibilidad en `description.xml`.

Estado actual: **8 de 8 esferas verificadas**, 83 recursos cada una. La prueba
en hardware está pendiente de que se instalen en la band; la estructura y el
formato son los mismos que usan las esferas que ya funcionan en la Band 6.

## 8. Copyright, marcas y originalidad

**Arte original.** Todo el arte de esta carpeta se dibuja con código:

- sol, nubes, luna, lluvia, nieve, tormenta y colinas;
- dígitos de siete segmentos;
- fuente de píxeles 5×7;
- marcos, iconos, etiquetas y textos.

No se importa ninguna imagen, icono, fuente TTF ni personaje de terceros. Los
`.hwt` y las vistas previas se generan a partir de esas formas.

**Código original.** `retroclima.py`, `hwtpack.py`, `pixelfont.py` y
`verify_retroclima.py` se escribieron para este proyecto. El formato `.hwt` es
un contenedor documentado por la comunidad; no se copia código de terceros.

**Marcas.** Honor, Huawei y Watch Fit son marcas de sus respectivos titulares.
Se mencionan solo para indicar compatibilidad. Este proyecto no está afiliado
ni patrocinado por ellos. No se usa ninguna marca de relojes en el nombre, el
arte ni los títulos de las esferas.

**Uso.** Puedes instalar y compartir las esferas gratis. Conserva el crédito y
no las vendas como producto oficial. Las condiciones completas están en
[`LICENCIA.md`](../LICENCIA.md).

## 9. Estructura del repositorio

```
retro-clima/
├─ README.md             índice general del repositorio
├─ LICENCIA.md           licencia global
├─ RETRO/                esta colección
│  ├─ README.md          documento principal (este archivo)
│  ├─ SPEC.md            especificación técnica
│  ├─ ESFERAS/
│  │  ├─ INDICE.md       tabla de archivos, tamaños y hashes
│  │  ├─ 00-PALETA.png   las ocho variantes juntas
│  │  ├─ 01-VERDE/       .hwt + vistas + LEEME
│  │  ├─ 02-AZUL/
│  │  ├─ 03-ROJO/
│  │  ├─ 04-ROSA/
│  │  ├─ 05-MORADO/
│  │  ├─ 06-CYAN/
│  │  ├─ 07-AMARILLO/
│  │  └─ 08-LCD/
│  └─ tools/
│     ├─ retroclima.py      dibujo, vistas previas y empaquetado
│     ├─ hwtpack.py         escritor del contenedor .hwt
│     ├─ pixelfont.py       fuente de píxeles 5×7
│     └─ verify_retroclima.py  verificador independiente
└─ COLORES/              colección analógica de colores
```

## 10. Reconstruir las esferas

Todo el arte se dibuja por código; no hacen falta recursos externos.

```powershell
cd tools
python -m pip install pillow
python retroclima.py --variant all
```

También se puede reconstruir una sola:

```powershell
python retroclima.py --variant verde
python retroclima.py --variant lcd
```

Los archivos se escriben en `ESFERAS/`. Para verificar:

```powershell
python verify_retroclima.py ..\ESFERAS
```

Salida esperada: `OK 8 faces`.

## 11. Créditos y uso

Diseño y código: **Miguel Caballero**.

Las esferas son de uso libre para instalar en tu reloj. Si las compartes,
mantén este README, la nota de compatibilidad y el crédito. No las vendas como
producto oficial de Honor, Huawei ni de ningún fabricante.

Si modificas el arte o el código, cambia el nombre y la versión para no
confundir tu variante con la colección original.
