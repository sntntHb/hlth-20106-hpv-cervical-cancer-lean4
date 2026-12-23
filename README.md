# HLTH-20106: Lean 4 Mathematical Model Formalization for HLTH-20106: HLTH-20106: Formal Epidemiological & Policy Theory for HPV Vaccination and Cervical Cancer Elimination in Sub-Saharan Africa (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20106-hpv-cervical-cancer-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20106-hpv-cervical-cancer-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25468238.svg)](https://doi.org/10.5281/zenodo.25468238)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) resolution of the core mathematical and vaccination-policy questions in **HLTH-20106** (Eric Asempah, *"Cervical Cancer Prevalence in sub-Saharan Africa and HPV Vaccination Policy: A Public Health Grand Challenge?"*, *Journal of Cancer Immunology* **3**(2), 87–97, 2021, `doi:10.33696/cancerimmunol.3.043`).

## Main Formalized Theorems (`HPVCervicalCancerResolution.lean`)
1. `single_dose_dominates_two_dose_iff`, `single_dose_ssa_witness`: Single-dose HPV protects strictly more adolescents per dollar than two-dose iff $e_2 < 2 e_1$, with exact rational SSA witness ($9/10 < 2 \cdot 4/5$).
2. `who_90_70_90_witness`: Exact rational verification that WHO 90-70-90 targets drive residual cervical cancer mortality strictly below $1/10$ ($>90\%$ reduction).
3. `girls_only_vs_gender_neutral_ngm`: Exact bipartite heterosexual NGM identity $R_0^2(v_F, v_M+\delta) - R_0^2(v_F+\delta, v_M) = k_{FM}k_{MF}e^2\delta(v_F - v_M)$, proving why prioritizing girls-only coverage strictly outperforms splitting doses to boys before female saturation.
4. `hpv_vax_screen_sos_optimum`: Exact SOS optimality for primary vaccination vs. secondary screening budget allocation.

## Citation

- **Version DOI (v1.0.0):** [10.5281/zenodo.25468238](https://doi.org/10.5281/zenodo.25468238)
- **Concept DOI (all versions):** [10.5281/zenodo.25468237](https://doi.org/10.5281/zenodo.25468237)
- **Zenodo Record:** https://zenodo.org/records/25468238

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
