# Fuentes de datos públicos — nota biofísica `L_sym`

La nota **no redistribuye** datos crudos ni tablas de los repositorios de origen. Solo cita identificadores públicos y estadísticas agregadas producidas por el autor.

## 1. Estructuras (`RCSB PDB`)

| PDB ID | Descripción general | Grupo en la nota |
|---|---|---|
| `1STN` | Nucleasa estafilocócica (SNase) | familia propia |
| `1PGA` | Dominio B1 de proteína G (GB1) | familia GB1 |
| `1EM7` | Dominio B1 de proteína G (GB1) | duplicado por homología con `1PGA` (contención `0.654`) |
| `2LZM` | Lisozima del fago T4 | familia T4 lisozima |
| `1L63` | Lisozima del fago T4 | duplicado por homología con `2LZM` (contención `0.937`) |
| `1BNI` | Barnasa (cadenas `A`, `B`, `C`; `A` primaria) | familia propia |
| `1CSP` | Proteína de choque frío | familia propia |
| `2RN2` | RNasa H | familia propia |
| `1FTG` | Flavodoxina | familia flavodoxina |
| `1FLV` | Flavodoxina | duplicado por homología con `1FTG` (contención `1.000`) |
| `1LZ1` | Lisozima (huevo de gallina) | familia propia |

- Acceso: <https://www.rcsb.org/> (consultar los términos de uso vigentes de wwPDB/RCSB PDB).
- Se usan coordenadas `C_α`, registros de cadena y `B-factors` públicos.

## 2. Mutaciones de estabilidad (`FireProtDB`)

- Base de datos pública de cambios de estabilidad proteica: <https://loschmidt.chemi.muni.cz/fireprotdb/>
- Campos usados: `|ΔΔG|`, `ΔΔG`, `ΔT_m`, secuencia `WT` y posición.
- Filtrado: coincidencia exacta de aminoácido `WT` contra los registros `C_α` del PDB; agregación por posición única de residuo (mediana entre mutaciones) y por familia independiente por secuencia (`k = 8`).
- La nota reporta el número de filas escaneadas (`5.465.660`), posiciones únicas (`514`) y mutaciones únicas (`2.151`); no redistribuye registros individuales.

## 3. Condiciones

Los datos de `RCSB PDB` y `FireProtDB` se rigen por sus propias licencias y condiciones de uso, que son independientes de las licencias de este repositorio (`NOTICE.md`).
