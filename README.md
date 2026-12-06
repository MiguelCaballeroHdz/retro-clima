# Esferas de Miguel Caballero

Colección de esferas **originales** para Honor/Huawei Band 6, 7, 8, 9 y 10 y
Huawei Watch Fit mini (pantalla `HWHD07`, 194×368 px). Todos los diseños están
**FINALIZADOS** y se instalan a mano con Gadgetbridge.

El repositorio se llama `retro-clima` por su primera colección, pero ahora
agrupa todas las esferas originales, separadas por estilo.

## Colecciones

| Estilo | Carpeta | Diseños | Estado |
|---|---|---|---|
| Retro digital con cielo | [`RETRO/`](RETRO/README.md) | 8 | **FINALIZADO** |
| Analógica de colores | [`COLORES/`](COLORES/README.md) | 6 | **FINALIZADO** |

### Retro

Ocho esferas digitales: siete colores neón sobre negro y una LCD invertida. El
cielo cambia según el clima del teléfono.

![Retro Clima](RETRO/ESFERAS/00-PALETA.png)

### Colores

La primera carátula analógica de platino y azul, más cinco variantes V7: Azul,
Chic Rosa, Jade, Cyan y Negro Diamante.

![Carátula Band 6 V7](COLORES/00-PALETA.png)

## Compatibilidad

| Dispositivo | ¿Sirve? |
|---|---|
| Honor Band 6, 7, 8, 9, 10 | **Sí** |
| Huawei Band 6, 7, 8, 9, 10 | **Sí** |
| Huawei Watch Fit mini | **Sí** |
| Honor / Huawei Band 11 | **No** (286×482) |
| Xiaomi, Amazfit, Samsung | **No** (usan otro formato) |

- Formato `.hwt`, pantalla `HWHD07`, 194×368 px.
- Sin AOD y sin animación.
- El AOD v2.2 solo existe en Band 8/9/10; no se usa aquí.

## Instalación manual

1. Copia el `.hwt` de la colección que quieras al teléfono.
2. Ábrelo con **Gadgetbridge** (Instalador de FW/App).
3. Comprueba el título y la versión, y pulsa **Instalar**.
4. Mantén la band despierta, cerca y conectada.

No extraigas el `.hwt`: es un ZIP por dentro, pero se instala tal cual.

## Originalidad y licencia

Todo el arte es de Miguel Caballero. No contiene imágenes, personajes,
logotipos, fuentes ni recursos de terceros. Los nombres de dispositivos se usan
solo para indicar compatibilidad; este proyecto no está afiliado a Honor,
Huawei ni a ningún fabricante.

Puedes instalar y compartir las esferas gratis, conservando el crédito. Las
condiciones completas están en [`LICENCIA.md`](LICENCIA.md).

Las colecciones privadas del autor no forman parte de este repositorio.

## Estructura

```
retro-clima/
├─ README.md          este índice
├─ LICENCIA.md        uso, créditos y marcas
├─ RETRO/             colección retro digital
│  ├─ README.md       documento principal de Retro
│  ├─ SPEC.md         especificación técnica
│  ├─ ESFERAS/        las ocho esferas
│  └─ tools/          renderer, empaquetador y verificador
└─ COLORES/           colección analógica de colores
   ├─ README.md
   ├─ INDICE.md
   ├─ 00-PLATINO-AZUL/
   ├─ 01-AZUL/
   ├─ 02-CHIC-ROSA/
   ├─ 03-JADE/
   ├─ 04-CYAN/
   └─ 05-NEGRO-DIAMANTE/
```
