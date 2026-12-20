# sci-code-audit-v0.6

**Benchmark de auditoría de código científico (`v0.6`, 30 casos `FLAWED`/`SOUND`) y nota metodológica sobre descriptores laplacianos frente a baselines geométricos en proteínas**

`Versión 0.6.0` · `2026-12-20` · Public release of two frozen, independently audited deliverables.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25440805.svg)](https://doi.org/10.5281/zenodo.25440805)

> **Licencias (resumen):** código `PolyForm Noncommercial 1.0.0` · datos del benchmark `CC BY-NC 4.0` · nota biofísica `CC BY-NC-ND 4.0`.
> **Uso comercial requiere licencia separada:** `juanssarquez@gmail.com`. Detalle en [Licencias](#5-licencias).

---

## Resumen (ES)

Este repositorio reúne dos productos de investigación independientes, congelados y verificados por `SHA-256`:

1. **`benchmark_v0.6` — Benchmark de Ciencia Negativa / auditoría de código científico.** `30` fragmentos crudos de Python anonimizados (`15 FLAWED` + `15 SOUND`), con etiqueta de verdad, hallazgo esperado y procedencia. Se publica junto a una evaluación aislada de `30` sesiones (`1` caso por sesión, sin fuga cruzada) para un modelo: **`28/30` = `93,33 %` de exactitud balanceada** (`TP = 14`, `TN = 14`, `FP = 1` en `SND-08`, `FN = 1` en `FLAW-01`).
2. **`nota_biofisica_lsym` — Nota metodológica (resultado negativo).** En `11` entradas públicas de `RCSB PDB` agrupadas en `8` familias proteicas independientes por secuencia (`FireProtDB`), los descriptores de los Laplacianos normalizado (`L_sym`) y combinatorio (`L`) **no superan** a baselines geométricos simples (grado de contacto, distancia al centroide, densidad de empaquetamiento) para predecir sensibilidad mutacional estática (`|ΔΔG|`) ni `B-factors` cristalográficos `C_α`.

Ninguno de los dos productos redistribuye datos crudos propietarios ni información personal. Todos los datos de origen son públicos (`RCSB PDB`, `FireProtDB`) y no se incluyen en este repositorio.

---

## Summary (EN)

This repository contains two independent, frozen research outputs:

1. **Scientific-code audit benchmark `v0.6`.** 30 anonymized raw Python snippets (15 `FLAWED` + 15 `SOUND`) with ground-truth labels, expected audit findings and provenance, plus a frozen isolated evaluation (one case per archived session) of one model: **28/30 = 93.33 % balanced accuracy** (`TP 14`, `TN 14`, `FP 1` on `SND-08`, `FN 1` on `FLAW-01`).
2. **Biophysics methodological note (negative result).** Across 11 public RCSB PDB entries clustered into 8 sequence-independent protein families (FireProtDB), symmetric-normalized and combinatorial graph-Laplacian descriptors **do not outperform** elementary geometric baselines (contact degree, distance to centroid, packing density) for static mutational sensitivity (`|ΔΔG|`) or crystallographic `C_α` B-factors.

License summary: code `PolyForm Noncommercial 1.0.0`; benchmark data `CC BY-NC 4.0`; note `CC BY-NC-ND 4.0`. **Commercial use requires a separate license** (`juanssarquez@gmail.com`). See [Licencias](#5-licencias).

---

## Contenido del repositorio

```text
sci-code-audit-v0.6/
├── README.md
├── LICENSE                          # PolyForm Noncommercial 1.0.0 (scripts)
├── LICENSE-DATA                     # CC BY-NC 4.0 (benchmark + evaluation JSON)
├── LICENSE-NOTE                     # CC BY-NC-ND 4.0 (biophysics note)
├── NOTICE.md                        # alcance de licencias, datos de terceros, marcas
├── CITATION.cff                     # metadatos de citación (GitHub)
├── .zenodo.json                     # metadatos para DOI en Zenodo
├── .gitignore
├── benchmark/
│   ├── benchmark_ciencia_negativa_v0_6.json   # benchmark (edición pública sanitizada)
│   ├── v06_isolated_eval_ember_xhigh.json     # evaluación aislada (benchmark_id neutralizado)
│   ├── SCORECARD.md                           # tabla por caso + desacuerdos
│   └── run_v06_isolated_eval.py               # runner sanitizado (sin rutas locales)
└── biophysics_note/
    ├── NOTA_METODOLOGICA_LSYM_PROTEINAS_2026.md  # nota (sección 5 adaptada a edición pública)
    └── PUBLIC_DATA_SOURCES.md                    # PDB IDs y fuentes públicas
```

---

## 1. Benchmark `v0.6` — auditoría de código científico

| Campo | Valor |
|---|---|
| `benchmark_id` (edición pública) | `SCI_CODE_AUDIT_BALANCED_v0.6` |
| Versión / fecha | `0.6.0` · `2026-12-19` |
| Casos | `30` (`15 FLAWED` + `15 SOUND`) |
| Anonimización | `anonymized: true`, `contains_pii: false`, `contains_raw_arrays: false` |
| Modo de evaluación | `1 caso por sesión archivada aislada` (cero fuga cruzada entre casos) |
| Resultado publicado | `v06_isolated_eval_ember_xhigh.json` |

### Evaluación aislada archivada

Modelo: `opencode/muse-ember-1.1-free#xhigh` · `30` sesiones · `97,0 s` totales.

| Métrica | Valor |
|---|---:|
| Verdaderos positivos (`TP`) | `14 / 15` |
| Verdaderos negativos (`TN`) | `14 / 15` |
| Falsos positivos (`FP`) | `1` (`SND-08`) |
| Falsos negativos (`FN`) | `1` (`FLAW-01`) |
| `INCONCLUSIVE` / errores de parseo | `0` |
| Exactitud · sensibilidad · especificidad | `93,33 %` · `93,33 %` · `93,33 %` |
| **Exactitud balanceada** | **`93,33 %` (`28 / 30`)** |

**Desacuerdos documentados (sin mover metas post hoc):**

- **`FLAW-01` (`FLAWED → SOUND`, falso negativo):** el modelo no penalizó que la matriz simétrica perturbada pudiera tener autovalores negativos (`λ_min = -18.444`), el error `+2` en Forman ni el efecto *look-elsewhere* (`7.871 ≈ 7.87`).
- **`SND-08` (`SOUND → FLAWED`, objeción estadística válida):** en un diseño pareado (`run_paired_reps`), comparar el solapamiento de IC95 marginales (Wilson) no sustituye un IC/test de la diferencia pareada (p. ej. McNemar). La etiqueta se conserva congelada en `v0.6` para no alterar el hash y se registra como candidata a revisión en `v0.7`.

El detalle por caso está en [`benchmark/SCORECARD.md`](benchmark/SCORECARD.md).

### Notas de integridad del benchmark

- Los dos JSON corresponden a la **edición pública sanitizada**: se neutralizaron únicamente `benchmark_id` y las cadenas internas de `provenance` (sustituidas por descripciones técnicas autocontenidas). Los fragmentos `raw_snippet`, etiquetas `ground_truth`, hallazgos esperados, predicciones y métricas no se modificaron (ver correspondencia de `SHA-256` en [Integridad](#4-integridad-y-procedencia)).
- **Contaminación:** al publicar los casos con su `ground_truth` y su `expected_audit_finding`, el benchmark deja de ser ciego para cualquier modelo entrenado con este repositorio. Las puntuaciones futuras sobre `v0.6` deben interpretarse como **no ciegas**; para evaluación ciega debe usarse una versión retenida (`v0.7+`).

---

## 2. Nota biofísica `L_sym` (resultado negativo)

**Título:** *Normalized vs. Combinatorial Graph Laplacians Fail to Outperform Simple Geometric Baselines on Static Stability (`|ΔΔG|`) and Crystallographic `B-factors` Across Eight Independent Protein Families*.

- **Datos públicos:** `11` entradas `RCSB PDB` → `8` familias independientes por secuencia (contención de 5-meros `< 0.40`); `FireProtDB` (`5.465.660` filas escaneadas; `514` posiciones únicas verificadas `WT`; `2.151` mutaciones únicas).
- **Estático (`|ΔΔG|`):** `packing_12A` supera a `L_sym^+` (`gnm_msf`) en `7/8` familias (Wilcoxon pareado `p = 0.0156`); la señal incremental de `L_sym^+` desaparece al controlar por `(deg_8A, dist_centroid, packing_12A)` (`ρ_p` mediano `+0.0780`, `p = 0.1953`). Omitir la deduplicación por homología (`k = 11`) produce un resultado marginal espurio (`ρ_p = +0.1054`, `p = 0.0420`).
- **`B-factors` (`7/8/10 Å`):** `L_sym^+` correlaciona (`ρ` mediano `+0.4092` a `8 Å`, `8/8`) pero queda por detrás del Laplaciano combinatorio clásico `L^+` (`7/8`, `p = 0.0156` a `8 Å`; `8/8`, `p = 0.0078` a `7 Å` y `10 Å`); el efecto aparente se desvanece al controlar por los tres baselines geométricos.
- **Variabilidad intracristal:** en `1BNI` (barnasa, cadenas `A/B/C`) las correlaciones cambian sustancialmente entre cadenas de la misma secuencia.

La nota no redistribuye datos crudos; las fuentes públicas están en [`biophysics_note/PUBLIC_DATA_SOURCES.md`](biophysics_note/PUBLIC_DATA_SOURCES.md).

---

## 3. Reproducción

**Requisitos:** Python 3.10+ y un ejecutable de OpenCode CLI para el runner.

```bash
# 1) Verificar integridad de los artefactos publicados
sha256sum benchmark/benchmark_ciencia_negativa_v0_6.json
sha256sum benchmark/v06_isolated_eval_ember_xhigh.json
sha256sum biophysics_note/NOTA_METODOLOGICA_LSYM_PROTEINAS_2026.md

# 2) Re-ejecutar la evaluación aislada (reanudable; escribe en runs/)
python benchmark/run_v06_isolated_eval.py \
  --cli /ruta/a/opencode-cli \
  --model "opencode/muse-ember-1.1-free#xhigh" \
  --out runs/v06_isolated_eval_ember_xhigh.json
```

- El runner es una versión **sanitizada** del original: sin rutas locales, con `--cli`, `--model`, `--out` y `--workers`; la lógica de prompt, parseo, métricas y reanudación es equivalente.
- La evaluación archivada se ejecutó con el modelo indicado; otros modelos pueden requerir otro formato de salida.
- La nota biofísica no incluye sus scripts de análisis en esta release pública (ver §5 de la nota).

---

## 4. Integridad y procedencia

### Hashes de los artefactos publicados

| Archivo | Bytes | `SHA-256` (edición pública `v0.6.0`) |
|---|---:|---|
| `benchmark/benchmark_ciencia_negativa_v0_6.json` | 28.090 | `f39ba430f08f97e0789d64d6a129f5922c571d56f27045f1da31af2de218c931` |
| `benchmark/v06_isolated_eval_ember_xhigh.json` | 14.199 | `40c0250599ed1e0dbfa8217ac9cbd87dab5de9b912927fe718d46eed33d311cd` |
| `biophysics_note/NOTA_METODOLOGICA_LSYM_PROTEINAS_2026.md` | 10.796 | `5d07d1ee04a2b8adcc6c81e5def4642f216644633b1ba5206775df1235f19eba` |

- **Correspondencia con el archivo interno congelado:**
  - `benchmark_ciencia_negativa_v0_6.json`: original `27.824 B` (`SHA-256: e78a831f4d5bbc6435d382fe3d8256087870ed82562a0727c01437d34c25eac6`) → pública solo cambia `benchmark_id` y `provenance`.
  - `v06_isolated_eval_ember_xhigh.json`: original `14.207 B` (`SHA-256: ebfa0e167b72dd2e40fbe1d768515bb9054346565d4eedad6c7cbf3dc1d135d2`) → pública solo cambia `benchmark_id`.
  - `NOTA_METODOLOGICA_LSYM_PROTEINAS_2026.md`: original `10.032 B` (`SHA-256: 6d68386bda4929b93d17ff610ba3c603ed7eb80863cde09f19f090c7fae6869b`) → pública solo cambia la línea de edición y la §5 (`Reproducibility`). El contenido científico de las §1–§4 no se modificó.

### Nota histórica

Ambos productos se desarrollaron en el marco de un programa interno de auditoría. Esta release pública es independiente: incluye únicamente los dos entregables, sus licencias y los metadatos de publicación. No contiene datos crudos, rutas locales, otros scripts ni documentación interna del programa.

---

## 5. Licencias

| Contenido | Licencia | Archivo | Resumen |
|---|---|---|---|
| Código (`benchmark/run_v06_isolated_eval.py`) | **PolyForm Noncommercial 1.0.0** | [`LICENSE`](LICENSE) | Uso personal, docencia e investigación no comercial; **no** uso comercial |
| Benchmark, evaluación y scorecard (`benchmark/*.json`, `SCORECARD.md`) | **CC BY-NC 4.0** | [`LICENSE-DATA`](LICENSE-DATA) | Copiar, redistribuir y adaptar con atribución, **sin** uso comercial |
| Nota biofísica (`biophysics_note/*.md`) | **CC BY-NC-ND 4.0** | [`LICENSE-NOTE`](LICENSE-NOTE) | Copiar y distribuir sin cambios, con atribución, **sin** uso comercial; sin obras derivadas |

**Notas importantes (no constituyen asesoramiento legal):**

- Las licencias `NC` **no** son "open source" (OSI) ni "open access" en el sentido de la definición de Budapest; son licencias de acceso público con restricción de uso comercial.
- Las licencias son **irrevocables** para las copias ya distribuidas bajo ellas: quien obtiene una copia bajo `NC` conserva esos derechos para siempre.
- La licencia protege la **expresión concreta** (el JSON curado, los scripts, el texto y las tablas de la nota); no protege ideas, métodos, hechos ni los datos de origen de terceros (`RCSB PDB`, `FireProtDB`), que conservan sus propias condiciones.

### Licencia comercial

El uso comercial (incluido entrenamiento de modelos, integración en productos o servicios, consultoría y auditoría remunerada, o redistribución como parte de una oferta comercial) **requiere una licencia escrita separada**.

**Contacto comercial:** `juanssarquez@gmail.com`

---

## 6. Citación

Los metadatos están en [`CITATION.cff`](CITATION.cff) y [`.zenodo.json`](.zenodo.json).

```text
Juan Camilo Suarez Sarquez (2026). Scientific-code audit benchmark v0.6 (FLAWED/SOUND) and
methodological note on graph-Laplacian descriptors vs. geometric baselines in proteins
(Version 0.6.0) [Software]. Zenodo. https://doi.org/10.5281/zenodo.25440805
```

- **DOI de esta versión (`v0.6.0`):** [`10.5281/zenodo.25440805`](https://doi.org/10.5281/zenodo.25440805) ([registro archivado](https://zenodo.org/records/25440805)).
- **DOI de concepto (todas las versiones):** [`10.5281/zenodo.25440804`](https://doi.org/10.5281/zenodo.25440804).

---

## 7. Limitaciones y advertencias

- **`benchmark_v0.6`:** `n = 30` casos, un solo modelo y una sola ejecución archivada; la exactitud `93,33 %` es descriptiva. Uno de los dos desacuerdos (`SND-08`) es una objeción estadística válida contra la etiqueta congelada; se conserva para no alterar el hash y se revisará en `v0.7`.
- **Nota biofísica:** `k = 8` familias con poder estadístico limitado; solo grafos binarios de contacto `C_α` (`7/8/10 Å`); sin enmascarar contactos de empaquetamiento cristalino; heterogeneidad de signo en `2RN2`. Es un resultado negativo con alcance acotado, no una equivalencia demostrada.
- **Contaminación:** ver la advertencia al final de la §1.

---

*Los datos de origen (`RCSB PDB`, `FireProtDB`) se rigen por sus propias condiciones y no se redistribuyen en este repositorio. Ver [`NOTICE.md`](NOTICE.md).*
