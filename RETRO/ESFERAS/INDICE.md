# Índice de esferas — Retro Clima 2.1.0

Ocho esferas listas para instalar. Todas usan el mismo formato: `.hwt`,
pantalla `HWHD07`, 194×368 px, versión 2.1.0, sin AOD y sin animación.
**Estado: FINALIZADO en las ocho.**

## Archivos

| # | Variante | Archivo | Tamaño | SHA-256 |
|---|---|---|---|---|
| 01 | Verde neón | `01-VERDE/01-VERDE.hwt` | 186 012 B (181,7 KB) | `54a5d73f7635bcc23ec672099547c54eaa4eccd3893923fdf7c0da73ded7d05f` |
| 02 | Azul neón | `02-AZUL/02-AZUL.hwt` | 184 778 B (180,4 KB) | `2e84ae42cfd04d2f1b657a6f26ee947ada858afd5c35537ef93785a4b2979ca6` |
| 03 | Rojo neón | `03-ROJO/03-ROJO.hwt` | 179 495 B (175,3 KB) | `3785b0841e30c801a6ee3143b1f525f15b3abbbe53d9b593c66e66b8de3474ab` |
| 04 | Rosa neón | `04-ROSA/04-ROSA.hwt` | 184 370 B (180,0 KB) | `871537051563b30d5017657c522b54cdbe63860b7f459a15e699c92422cdc35f` |
| 05 | Morado neón | `05-MORADO/05-MORADO.hwt` | 182 495 B (178,2 KB) | `053e2f04251e60de82eb41d9db4656e28730bacc414afe9be8e81dd3d2e7f7a6` |
| 06 | Cyan neón | `06-CYAN/06-CYAN.hwt` | 187 078 B (182,7 KB) | `860756e9aa1c414a4d77a5de893ec6f0683bbf3d48d13c6f8748bebb74eb1866` |
| 07 | Amarillo neón | `07-AMARILLO/07-AMARILLO.hwt` | 188 600 B (184,2 KB) | `b96fc83e3256008d26b8d5f60530bd1559b09b62db833eadb0693b8be6efccb2` |
| 08 | LCD invertida | `08-LCD/08-LCD.hwt` | 143 504 B (140,1 KB) | `95c8e9ece864fc81e81dd54efdc4c6948dd820ee506d796ec7a9ab6c9573a56e` |

Cada carpeta incluye además `VISTA_DIA.png`, `VISTA_NOCHE.png`,
`VISTA_LLUVIA.png` y `LEEME.txt`.

## Instalación rápida

1. Copia el `.hwt` de la variante que quieras al teléfono.
2. Ábrelo con **Gadgetbridge** (Instalador de FW/App).
3. Comprueba que el título empiece por **Retro Clima** y pulsa **Instalar**.
4. Mantén la band despierta, cerca y conectada a Gadgetbridge.

No extraigas el `.hwt`: es un ZIP por dentro, pero se instala tal cual.

## Compatibilidad

| Dispositivo | ¿Sirve? |
|---|---|
| Honor Band 6, 7, 8, 9, 10 | **Sí** |
| Huawei Band 6, 7, 8, 9, 10 | **Sí** |
| Huawei Watch Fit mini | **Sí** |
| Honor / Huawei Band 11 | **No** (286×482) |
| Xiaomi, Amazfit, Samsung | **No** (otro formato) |

El AOD v2.2 solo existe en Band 8/9/10; estas esferas no lo usan.

## Comprobar un archivo

En PowerShell:

```powershell
Get-FileHash .\01-VERDE\01-VERDE.hwt -Algorithm SHA256
```

En Linux o macOS:

```bash
sha256sum 01-VERDE/01-VERDE.hwt
```

El hash debe coincidir con la tabla. Si no coincide, el archivo se copió mal o
se modificó; vuelve a descargarlo.

## Verificación de la colección

Desde `tools/`:

```powershell
python verify_retroclima.py ..\ESFERAS
```

Salida esperada: `OK 8 faces`. El verificador comprueba cabecera, protobuf,
FAT, los 83 recursos, el mapa de clima y los píxeles de cada imagen.
