# Índice de Colores — Carátula Band 6

Seis diseños analógicos, todos **FINALIZADOS**. Formato `.hwt`, pantalla
`HWHD07`, 194×368 px, sin AOD y sin animación.

## Archivos

| # | Diseño | Archivo | Versión | Tamaño | SHA-256 | Estado |
|---|---|---|---|---|---|---|
| 00 | Platino y Azul | `00-PLATINO-AZUL/00-PLATINO-AZUL.hwt` | 2.1.3 | 228 387 B | `70f635447edc425678d3b22084507b291cae1bd4faa5c1613b1869164ce4f0c9` | **FINALIZADO** |
| 01 | Azul | `01-AZUL/01-AZUL.hwt` | 2.7.0 | 270 937 B | `d783da5b4f059b986a5340fcd13924209f2b44e938f35e4a0e0bbe7f3adcc305` | **FINALIZADO** |
| 02 | Chic Rosa | `02-CHIC-ROSA/02-CHIC-ROSA.hwt` | 2.7.0 | 303 696 B | `34d68f967ddb0e8718711749de108558addedbd17b518a308867b467f1c33dd9` | **FINALIZADO** |
| 03 | Jade | `03-JADE/03-JADE.hwt` | 2.7.0 | 277 474 B | `371c3f53f6e0bf2a16a38506e714eee347f773775581fc0a3e238459da3be927` | **FINALIZADO** |
| 04 | Cyan | `04-CYAN/04-CYAN.hwt` | 2.7.0 | 299 449 B | `461d53892955c2cdea7e138e7f6cc4cf9cba635adb55cc5a405984f5a33e2cc` | **FINALIZADO** |
| 05 | Negro Diamante | `05-NEGRO-DIAMANTE/05-NEGRO-DIAMANTE.hwt` | 2.7.0 | 203 337 B | `28b7bd2a72b8b3f2d7c5bc199c214962852b504b946bf99925960808072f2951` | **FINALIZADO** |

Cada carpeta incluye además `VISTA_PREVIA.png` y `LEEME.txt`.

## Instalación rápida

1. Copia el `.hwt` de la variante que quieras al teléfono.
2. Ábrelo con **Gadgetbridge** (Instalador de FW/App).
3. Comprueba el título `Caratula Band 6 ...` y la versión.
4. Pulsa **Instalar** y mantén la band despierta y cerca.

## Compatibilidad

| Dispositivo | ¿Sirve? |
|---|---|
| Honor Band 6, 7, 8, 9, 10 | **Sí** |
| Huawei Band 6, 7, 8, 9, 10 | **Sí** |
| Huawei Watch Fit mini | **Sí** |
| Honor / Huawei Band 11 | **No** (286×482) |
| Xiaomi, Amazfit, Samsung | **No** (otro formato) |

## Comprobar un archivo

En PowerShell:

```powershell
Get-FileHash .\01-AZUL\01-AZUL.hwt -Algorithm SHA256
```

En Linux o macOS:

```bash
sha256sum 01-AZUL/01-AZUL.hwt
```

El hash debe coincidir con la tabla. Si no coincide, el archivo se copió mal o
se modificó; vuelve a descargarlo.

## Verificación

- La primera carátula se verificó contra el render del taller (SPEC 1/2).
- Las cinco V7 se volvieron a decodificar y se compararon con su preview; la
  diferencia media fue de 0,025–0,029 sobre 255, atribuible al borde del arco.
- Los hashes de esta tabla coinciden con los archivos publicados.
