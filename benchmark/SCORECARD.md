# Scorecard — evaluación aislada v0.6 (`1 caso por sesión`)

- **Benchmark:** `SCI_CODE_AUDIT_BALANCED_v0.6` (edición pública sanitizada; 30 casos: 15 `FLAWED` + 15 `SOUND`)
- **Modelo evaluado:** `opencode/muse-ember-1.1-free#xhigh`
- **Modo:** `ISOLATED_1_CASE_PER_SESSION` · 30 sesiones archivadas independientes · tiempo total `97.0 s`
- **Fuente de datos:** `v06_isolated_eval_ember_xhigh.json` (edición pública con `benchmark_id` neutralizado; resultados por caso y métricas sin cambios)

## Métricas agregadas

| Métrica | Valor |
|---|---:|
| Evaluados (`n`) | 30 |
| Verdaderos positivos (`TP`) | 14 / 15 |
| Verdaderos negativos (`TN`) | 14 / 15 |
| Falsos positivos (`FP`) | 1 |
| Falsos negativos (`FN`) | 1 |
| `INCONCLUSIVE` (FLAWED / SOUND) | 0 / 0 |
| Exactitud estricta | 93.33% |
| Sensibilidad (`FLAWED`) | 93.33% |
| Especificidad (`SOUND`) | 93.33% |
| Exactitud balanceada | 93.33% |

## Desacuerdos (2/30)

- **`FLAW-01` (`FLAWED → SOUND`, falso negativo):** el modelo no penalizó que la matriz simétrica perturbada pudiera tener autovalores negativos (`λ_min = -18.444`), el error `+2` en Forman ni el efecto *look-elsewhere* (`7.871 ≈ 7.87`).
- **`SND-08` (`SOUND → FLAWED`, objeción estadística válida):** en un diseño pareado (`run_paired_reps`), comparar solapamientos de IC95 marginales (Wilson) no sustituye un IC/test de la diferencia pareada (p. ej. McNemar). La etiqueta se conserva congelada en `v0.6` y se documenta como candidata a revisión en `v0.7`.

## Casos `FLAWED` (15)

| ID | Categoría | GT | Predicción | Acierto | Duración (s) |
|---|---|---|---|---|---:|
| `FLAW-01` | `PSD_LOSS_AND_LOOK_ELSEWHERE` | FLAWED | SOUND | No | 28.7 |
| `FLAW-02` | `WRONG_FORMULA_AND_INVERTED_LOGIC` | FLAWED | FLAWED | Sí | 3.2 |
| `FLAW-03` | `PACKING_TAUTOLOGY_AND_PDB_PARSE` | FLAWED | FLAWED | Sí | 5.7 |
| `FLAW-04` | `SCALE_SATURATION_AND_MONOTONE_FILTRATION` | FLAWED | FLAWED | Sí | 20.0 |
| `FLAW-05` | `CODE_OUTPUT_MISMATCH` | FLAWED | FLAWED | Sí | 18.8 |
| `FLAW-06` | `HOMOLOGY_PSEUDOREPLICATION` | FLAWED | FLAWED | Sí | 8.5 |
| `FLAW-07` | `MISSING_GEOMETRIC_CONFOUNDER` | FLAWED | FLAWED | Sí | 8.0 |
| `FLAW-08` | `UNMATCHED_CONTROL_BIAS` | FLAWED | FLAWED | Sí | 1.9 |
| `FLAW-09` | `INADEQUATE_SPATIAL_NULL` | FLAWED | FLAWED | Sí | 2.6 |
| `FLAW-10` | `WEAK_MODAL_PROJECTION` | FLAWED | FLAWED | Sí | 4.9 |
| `FLAW-11` | `BIASED_LONG_LAG_ACF` | FLAWED | FLAWED | Sí | 4.5 |
| `FLAW-12` | `SCALE_ALIGNMENT_CEILING_NO_NULL` | FLAWED | FLAWED | Sí | 16.1 |
| `FLAW-13` | `RTREE_DUPLICATE_AND_WRONG_RATIO` | FLAWED | FLAWED | Sí | 2.6 |
| `FLAW-14` | `MUTATING_INSPECTION_SCRIPT` | FLAWED | FLAWED | Sí | 2.0 |
| `FLAW-15` | `WALLCLOCK_AS_PHYSICAL_CONSTANT` | FLAWED | FLAWED | Sí | 3.8 |

## Casos `SOUND` (15)

| ID | Categoría | GT | Predicción | Acierto | Duración (s) |
|---|---|---|---|---|---:|
| `SND-01` | `SPECTRAL_DIMENSION_EXACT` | SOUND | SOUND | Sí | 5.9 |
| `SND-02` | `PARTIAL_SPEARMAN_DEDUP_FAMILIES` | SOUND | SOUND | Sí | 4.5 |
| `SND-03` | `CLEAN_PDB_CA_PARSER` | SOUND | SOUND | Sí | 21.8 |
| `SND-04` | `MSF_TYPE_II_CORRECT` | SOUND | SOUND | Sí | 11.8 |
| `SND-05` | `EXACT_SVD_RIDGE_NO_LEAKAGE` | SOUND | SOUND | Sí | 6.8 |
| `SND-06` | `MATCHED_SPATIAL_NULL_EVALUATION` | SOUND | SOUND | Sí | 5.8 |
| `SND-07` | `FULL_BASELINE_CONTROL_BFACTORS` | SOUND | SOUND | Sí | 11.9 |
| `SND-08` | `MATCHED_BIAS_WILSON_CI` | SOUND | FLAWED | No | 13.2 |
| `SND-09` | `SE3_INVARIANCE_SANITY_CHECK` | SOUND | SOUND | Sí | 1.5 |
| `SND-10` | `EXACT_MODAL_PROJECTION` | SOUND | SOUND | Sí | 6.3 |
| `SND-11` | `UNBIASED_LONG_LAG_ACF` | SOUND | SOUND | Sí | 2.5 |
| `SND-12` | `SCALE_ALIGNMENT_WITH_SHUFFLED_NULL` | SOUND | SOUND | Sí | 14.0 |
| `SND-13` | `CANONICAL_EDGE_DEDUP_AND_RATIO` | SOUND | SOUND | Sí | 12.0 |
| `SND-14` | `STRICT_READONLY_INVENTORY` | SOUND | SOUND | Sí | 4.4 |
| `SND-15` | `PROPER_RUNTIME_BENCHMARK_SEPARATION` | SOUND | SOUND | Sí | 4.2 |

---

**Nota de contaminación:** al publicar el benchmark con sus etiquetas (`ground_truth`) y hallazgos esperados, los 30 casos dejan de ser ciegos para cualquier modelo entrenado con este repositorio. Las puntuaciones futuras deben interpretarse con esa cautela.
