# Normalized vs. Combinatorial Graph Laplacians Fail to Outperform Simple Geometric Baselines on Static Stability (`|ΔΔG|`) and Crystallographic `B-factors` Across Eight Independent Protein Families

**Tipo de documento:** Nota metodológica corta (borrador técnico listo para revisión / repositorio)  
**Fecha:** `2026-12-19`  
**Edición pública:** `2026-12-20` (sección 5 adaptada para distribución en repositorio; contenido científico sin cambios).  
**Alcance y datos:** Solo datos públicos (`RCSB PDB`, `FireProtDB`), sin información identificadora ni arreglos propietarios.

---

## Abstract

Topological and spectral node descriptors derived from protein contact networks are frequently proposed to predict mutational sensitivity (`|ΔΔG|`) and thermal flexibility (`B-factors`). Here we systematically benchmark residue-level descriptors of the symmetric normalized Laplacian ($L_{\text{sym}} = I - D^{-1/2}AD^{-1/2}$) and the classic combinatorial Kirchhoff Laplacian ($L = D - A$, Gaussian Network Model, GNM) against three elementary rotation-invariant geometric baselines—contact degree (`deg_8A`), Euclidean distance to centroid (`dist_centroid`), and inverse-square packing density (`packing_12A`)—across 11 public PDB entries clustered into **8 sequence-independent protein families** (5-mer containment `< 0.40`). On **static mutational sensitivity** (`|ΔΔG|`, `514` unique `WT`-verified residue positions, `2,151` unique mutations in `FireProtDB`), `packing_12A` outperforms `L_sym^+` (`gnm_msf`) in `7/8` families (paired Wilcoxon `p = 0.0156`), and the incremental signal of `L_sym^+` vanishes when controlling for `(deg_8A, dist_centroid, packing_12A)` (`median ρ_p = +0.0780`, `p = 0.1953` by representative; `p = 0.1484` by cluster mean; `10 Å` cutoff: `-0.0221`, `p = 1.0`). Crucially, omitting homology deduplication (`k = 11`, double-counting GB1, T4 lysozyme, and flavodoxin pairs) produces a spurious marginal result (`ρ_p = +0.1054`, `p = 0.0420`). On **dynamic crystallographic `B-factors`** (`7, 8, 10 Å`), `L_sym^+` recovers positive correlation (`median ρ = +0.4092` at `8 Å`, `8/8`) yet consistently trails classic unnormalized `L^+` (`7/8`, `p = 0.0156` at `8 Å`; `8/8`, `p = 0.0078` at `7 Å` and `10 Å`). Although `L_sym^+` appears strongly informative after controlling for `packing_12A` alone (`ρ_p = +0.2193`, `8/8`, `p = 0.00781`), adding `dist_centroid` eliminates the consistent effect across all three cutoffs (`7 Å: -0.0084`; `8 Å: +0.0814, p = 0.1484`; `10 Å: +0.0338`). Finally, intra-crystal comparison of barnase (`1BNI`) chains `A`, `B`, and `C` illustrates substantial modulation of `B-factor` correlations by crystallographic environment (`ρ_pack` shifting from `-0.357` to `-0.647`).

---

## 1. Introduction & Motivation

Two recurring pitfalls inflate reported gains for spectral descriptors on protein structures:
1. **Pseudoreplication:** treating multiple mutations at the same residue position, or near-identical PDB entries (e.g., `1EM7`/`1PGA` GB1 variants, `1L63`/`2LZM` T4 lysozyme, `1FTG`/`1FLV` flavodoxin), as independent replicates.
2. **Incomplete geometric baselines:** evaluating spectral scores without controlling simultaneously for local burial (`deg_8A`, `packing_12A`) and global position (`dist_centroid`).

We evaluate both static (`FireProtDB` `ΔΔG`, `|ΔΔG|`, `ΔT_m`) and dynamic (`C_α` crystallographic `B-factors`) targets under strict homology deduplication, exact `WT` amino-acid alignment, and cutoff sensitivity (`7, 8, 10 Å`).

---

## 2. Methods

- **Structures (`11` PDBs → `8` independent families, 5-mer containment `≥ 0.40`):** `1STN`, `1PGA` (`1EM7` clustered, `0.654`), `2LZM` (`1L63` clustered, `0.937`), `1BNI` (chain `A` primary; chains `B`/`C` audited separately), `1CSP`, `2RN2`, `1FTG` (`1FLV` clustered, `1.000`), and `1LZ1`.
- **Sequence alignment (`FireProtDB`, `5,465,660` rows scanned):** automatic integer sequence-offset detection requiring exact `WT` amino-acid match against PDB `C_α` records (`100.0%` match in `7/8` representatives; `93.79%` in `1STN` due to unresolved terminal residues).
- **Primary unit of inference:** within protein = unique residue position (median across mutations at that position); across proteins = independent sequence family (`k = 8`, both representative-based and within-cluster averaged).
- **Features:**
  - *Baselines:* `deg_8A`, `dist_centroid` (`‖x_i − x̄‖`), `packing_12A` (`Σ_{d≤12Å} 1/d²`).
  - *Normalized Laplacian (`L_sym = I − D^{-1/2} A D^{-1/2}`):* `gnm_msf` (`(L_sym^+)_ii`), `fiedler_sq`, `low5_energy`, `high_energy`.
  - *Classic Kirchhoff Laplacian (`L = D − A`, GNM):* `gnm_msf_unnorm` (`(L^+)_ii`).
- **Invariance control:** `SE(3)` proper rotation + translation on `1STN` (`det(Q)=1.0`, `max|Δλ|=0.0`, `max|Δgnm_msf|=0.0`, `max|Δpacking_12A|=2.11e-15`).
- **Statistics:** Spearman `ρ`, partial Spearman on rank residuals (`df = n - 2 - p`), two-sided Wilcoxon signed-rank test across the `k = 8` families (no invented pass/fail thresholds; continuous effects and counts reported).

---

## 3. Results

### Table 1. Static Mutational Sensitivity (`|ΔΔG|`, unique position medians, `k = 8` independent families, `8.0 Å`)

| Feature | Type | Median `ρ` (`n+/n-`) | Wilcoxon `p` | Median `ρ_p` ctrl `(deg, dist, pack)` | Wilcoxon `p` (`ρ_p`) |
|---|---|---:|---:|---:|---:|
| `packing_12A` | Geometric baseline | **`+0.5433`** (`8/0`) | `0.00781` | *(ctrl `deg, dist`: `+0.1905`)* | `0.03906` |
| `deg_8A` | Geometric baseline | `+0.4475` (`8/0`) | `0.00781` | — | — |
| `dist_centroid` | Geometric baseline | `-0.4273` (`0/8`) | `0.00781` | — | — |
| `gnm_msf_unnorm` | Kirchhoff `L^+` | `-0.5061` (`0/8`) | `0.00781` | `-0.0307` (`2/6`) | `0.1953` |
| `gnm_msf` | **`L_sym^+`** | `-0.1632` (`0/8`) | `0.00781` | **`+0.0780`** (`5/3`) | **`0.1953`** |
| `high_energy` | `L_sym` | `-0.2246` (`0/8`) | `0.00781` | `-0.0107` (`4/4`) | `0.6406` |
| `low5_energy` | `L_sym` | `-0.1872` (`3/5`) | `0.1094` | `+0.0546` (`5/3`) | `0.2500` |
| `fiedler_sq` | `L_sym` | `-0.0558` (`2/6`) | `0.1094` | `-0.1107` (`2/6`) | `0.3828` |

- **Paired comparison (`|ρ|`):** `|gnm_msf|` trails `|packing_12A|` in `7/8` families for `|ΔΔG|` (`Δ|ρ| = -0.2574`, `p = 0.0156`) and `8/8` for signed `ΔΔG` (`Δ|ρ| = -0.2410`, `p = 0.0078`).
- **Homology trap:** without deduplicating (`k = 11`), `gnm_msf | (deg, dist, pack)` yields `ρ_p = +0.1054` (`8/11`, `p = 0.0420`). After clustering (`k = 8`), representative-based (`p = 0.1953`) and cluster-mean (`p = 0.1484`) analyses agree. At `10 Å`, `ρ_p = -0.0221` (`p = 1.0`).
- **Algebraic mechanism:** `L_sym = D^{-1/2} L D^{-1/2}` normalizes out local degree `d_i` (`ρ(gnm_msf, deg_8A)` spans `-0.567` to `+0.184`), discarding the burial signal driving static `|ΔΔG|`, whereas unnormalized `L^+` retains strong collinearity with `packing_12A` (`ρ = -0.802` to `-0.962`).

### Table 2. Dynamic Thermal Mobility (`C_α` Crystallographic `B-factors`, `k = 8` independent families)

| Feature | Median `ρ` (`8 Å`) | `ρ_p` ctrl `pack` (`8 Å`) | `ρ_p` ctrl `(deg, dist, pack)` (`7 Å / 8 Å / 10 Å`) |
|---|---:|---:|---:|
| `dist_centroid` | **`+0.5806`** (`8/0`, `p=0.0078`) | — | — |
| `packing_12A` | **`-0.5675`** (`0/8`, `p=0.0078`) | — | — |
| `gnm_msf_unnorm` (`L^+`) | **`+0.5207`** (`8/0`, `p=0.0078`) | `+0.1321` (`p=0.1484`) | `-0.0335 / +0.0964 / +0.0260` |
| `gnm_msf` (`L_sym^+`) | **`+0.4092`** (`8/0`, `p=0.0078`) | **`+0.2193`** (`8/0`, **`p=0.0078`**) | **`-0.0084 / +0.0814 / +0.0338`** |

- **`L^+` vs `L_sym^+` (paired `|ρ|`):** classic `L^+` outperforms `L_sym^+` in `8/8` families at `7 Å` (`p=0.0078`), `7/8` at `8 Å` (`p=0.0156`), and `8/8` at `10 Å` (`p=0.0078`).
- **`dist_centroid` confounder:** `L_sym^+` tracks `dist_centroid` (`ρ = +0.43` to `+0.83`); controlling for `packing_12A` alone leaves apparent signal (`+0.2193`, `8/8`), which drops when `dist_centroid` and `deg_8A` are included (`+0.0814`, `p = 0.1484`).
- **Architectural heterogeneity (`8 Å`, exploratory):** multi-domain/hinge proteins (`2LZM`: `ρ_p = +0.364`; `1BNI`: `+0.563`) show stronger residual mode correlations than compact single-domain scaffolds (`2RN2`: `+0.066`; `1FTG`: `-0.028`).

### Table 3. Intra-Crystal Chain Variability (`1BNI` Barnase Homotrimer, `N = 108` per chain, `8.0 Å`)

| Chain | `B-factor` mean ± std | `ρ(packing_12A, B)` | `ρ(gnm_msf, B)` |
|---|---:|---:|---:|
| `A` | `16.64 ± 7.03` | `-0.3904` | `+0.3067` |
| `B` | `15.97 ± 11.69` | `-0.3572` | `+0.2603` |
| **`C`** | **`10.77 ± 4.93`** | **`-0.6474`** | **`+0.5295`** |

Even within identical sequences in the same crystal lattice, intermolecular crystal contacts shift baseline and spectral correlations substantially.

---

## 4. Limitations (Red Team Audit)

1. **Non-superiority ≠ equivalence:** `k = 8` protein families yield discrete Wilcoxon `p`-values and limited power for small effects (`|ρ_p| < 0.10`).
2. **Scope of graph construction:** only binary `C_α` contact graphs (`7, 8, 10 Å`) were tested; weighted springs, side-chain `C_β`/all-atom contacts, and directional `ANM` models were not evaluated.
3. **Crystal packing:** intermolecular lattice contacts were not masked, as evidenced by `1BNI` chains `A`/`B`/`C`.
4. **Signed `ΔΔG` heterogeneity:** `2RN2` exhibited opposite sign for `packing_12A` (`-0.1461`) relative to the other 7 families.
5. **Collinearity & suppression:** `gnm_msf`, `deg_8A`, `dist_centroid`, and `packing_12A` share variance; residual partial correlations should be interpreted cautiously without leave-one-family-out stability checks.

---

## 5. Reproducibility

This note was produced read-only from public data:
- **Structures (`RCSB PDB`):** `1STN`, `1PGA`, `1EM7`, `2LZM`, `1L63`, `1BNI`, `1CSP`, `2RN2`, `1FTG`, `1FLV`, `1LZ1` (see `PUBLIC_DATA_SOURCES.md`).
- **Mutational data (`FireProtDB`):** `|ΔΔG|`, `ΔΔG` and `ΔT_m` records filtered to exact `WT` amino-acid matches against PDB `C_α` records.
- **Pipeline (outline):** parse `C_α` records; build binary contact graphs at `7 / 8 / 10 Å`; compute `L_sym^+` and `L^+` descriptors plus the geometric baselines (`deg_8A`, `dist_centroid`, `packing_12A`); aggregate to unique residue positions (median across mutations) and to `k = 8` sequence-independent families (5-mer containment); within-family Spearman and partial Spearman on rank residuals; two-sided Wilcoxon signed-rank across families; `SE(3)` invariance sanity check on `1STN`.

Analysis scripts and raw aggregate outputs are not redistributed in this public release; they are available from the author on request under the license of this repository. All statistics cited in the abstract are reported in the tables of Sections 3–4.
