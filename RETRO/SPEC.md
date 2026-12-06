# SPEC: Retro Clima

Estado: **2.1.0** · 8 variantes · colección pública · **FINALIZADO**.

La historia completa, de la Spec 0 a la versión final, está en
[`README.md`](README.md). La tabla de archivos y hashes está en
[`ESFERAS/INDICE.md`](ESFERAS/INDICE.md). Las condiciones de uso están en
[`LICENCIA.md`](../LICENCIA.md).

## 1. Objetivo

Hacer una colección de esferas digitales retro para la Honor Band 6 con un
cielo que cambia según el clima: siete variantes sobre negro neón y una
variante de LCD invertida. El diseño se dibuja por completo con código, sin
arte de terceros ni personajes con derechos.

## 2. Formato y compatibilidad

| Campo | Valor |
|---|---|
| Extensión | `.hwt` |
| Pantalla | `HWHD07` |
| Lienzo | 194 × 368 px |
| Versión de formato | 2.1.0 |
| AOD | No |
| Animación | No |
| Firma | No requiere |

Compatible con Honor/Huawei Band 6, 7, 8, 9, 10 y Watch Fit mini. **No**
compatible con Band 11 (286×482), Xiaomi, Amazfit ni Samsung. El AOD v2.2
solo aplica a Band 8/9/10 y no se usa aquí.

## 3. Lenguaje visual

- Reloj digital de los ochenta: dígitos de siete segmentos, fuente de píxeles
  5×7, etiquetas en mayúsculas y microtexto.
- Ventana de cielo con esquinas redondeadas y paisaje de colinas.
- Borde luminoso (neón) o marco oscuro sobre LCD verde.
- Sin degradados fotográficos ni brillos metálicos: el look es plano y
  legible a 194 px de ancho.

## 4. Geometría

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

## 5. Elementos del layout

La Band 6 solo honra cuatro elementos, igual que las esferas de fábrica:

| Elemento | Contenido |
|---|---|
| 0 | Fondo estático: marco, etiquetas, iconos, guías y segmentos fantasma |
| 1 | Hora, segundos y selección de clima |
| 2 | Fecha: día de la semana, decenas/unidades de día y mes |
| 3 | Temperatura nativa + pasos + batería |

La temperatura y los valores viven en el elemento 3 para que el firmware no
pierda capas.

## 6. Recursos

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

Los cielos son imágenes de 194×368 con transparencia fuera de la ventana.
El texto de condición y el pie se hornean en cada cielo para que siempre
coincidan con el dibujo.

## 7. Clima

Códigos del teléfono y estado dibujado:

```
WEATHER_MAP = [0, 0, 3, 1, 1, 2, 6, 5, 1, 1, 1]
```

| Código | Estado |
|---|---|
| 0 | sol |
| 1 | sol |
| 2 | luna |
| 3 | nubes |
| 4 | nubes |
| 5 | lluvia |
| 6 | tormenta |
| 7 | nieve |
| 8 | nubes |
| 9 | nubes |
| 10 | nubes |

La selección usa `valueType = 53` en el elemento 1. El estado `moonclouds`
existe como recurso, pero no está mapeado: el teléfono no envía un código de
"noche nublada". Se deja para futuras versiones o para carátulas manuales.

## 8. Valores dinámicos

| Dato | Capa | valueType |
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

## 9. Paletas

Negro neón (fondo `#040506`):

| Variante | Acento | Dígito superior | Dígito inferior |
|---|---|---|---|
| Verde | `#39FF88` | `#C8FFDE` | `#2FE878` |
| Azul | `#3DA9FF` | `#C4E6FF` | `#2F8BF0` |
| Rojo | `#FF4D5E` | `#FFC6CC` | `#EF3548` |
| Rosa | `#FF6FD8` | `#FFD0F1` | `#F04FC4` |
| Morado | `#B36BFF` | `#E4CCFF` | `#9B4DF0` |
| Cyan | `#38F5FF` | `#C6FBFF` | `#1FDDE8` |
| Amarillo | `#FFE24A` | `#FFF7B8` | `#F0C92E` |

LCD invertida:

| Rol | Color |
|---|---|
| Fondo superior | `#C4D0B6` |
| Fondo inferior | `#A6B599` |
| Panel de día | `#9EAE91` |
| Panel de noche | `#8C9D7F` |
| Tinta / dígitos | `#1B2118` |
| Texto secundario | `#4C5848` |
| Marco | `#2B3428` |

La LCD dibuja segmentos apagados ("fantasma") detrás del reloj y un bisel
negro alrededor del módulo verde.

## 10. Arte del cielo

- **Sol:** disco cálido con ocho rayos.
- **Nubes:** tres óvalos y una base redondeada; una nube secundaria más
  pequeña.
- **Luna:** creciente recortada sobre el panel.
- **Luna con nubes:** luna pequeña y nube delante.
- **Lluvia:** nube con gotas estáticas (no animadas).
- **Nieve:** nube con copos de seis puntas.
- **Tormenta:** nube oscura con rayo.

Colinas: dos elipses y una cresta iluminada. En noche se añaden estrellas.
La ventana se recorta con máscara redondeada. No hay GIF ni secuencias.

## 11. Empaquetado

`tools/hwtpack.py` escribe el contenedor:

```
com.huawei.watchface =
  <header BBHHHII> <layout protobuf> <FAT> <body>
body = "UUUU\x01\x00\x00\x01" + bloques de imagen
bloque = "45 23 88 88" + u16 ancho + u16 alto + BGRA/RLE
```

El ZIP incluye `description.xml`, `preview/cover.jpg` (506×960) y
`preview/icon_small.jpg` (206×390).

Cada compilación ejecuta un autotest que comprueba:

- cabecera y banderas;
- longitudes de protobuf, FAT y cuerpo;
- marcador `UUUU...`;
- número de recursos y offsets;
- marcador y tamaño de cada bloque;
- recuento de píxeles de cada imagen;
- que el layout no referencie la miniatura `001`.

## 12. Límites conocidos

- Sin AOD ni animación: el formato v2.1 de la Band 6 no los admite.
- El teléfono solo distingue día/noche en el clima despejado; no hay código
  para noche nublada ni noche lluviosa.
- La temperatura depende del teléfono y de los permisos de Gadgetbridge.
- La LCD clara puede consumir algo más en AMOLED que la neón sobre negro.
- La esfera no cambia de color ni de estado sola: el color es fijo por
  variante y el cielo depende del clima.

## 13. Arte original

Todo el arte de esta carpeta se dibuja por código. No incluye imágenes,
logotipos, marcas ni personajes de terceros. "Retro Clima" es un nombre
original y los títulos de las esferas no usan marcas de fabricantes.

## 14. Historial

| Versión | Cambio |
|---|---|
| 2.1.0 | Primera colección pública: 7 neón + LCD, 7 cielos, 83 recursos. |
