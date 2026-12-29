# The Eight-Step Arithmetic-Ceiling Ladder: Consecutive Algebraic-Hit Dichotomies Across Archimedean, Cyclotomic, Function-Field, Elliptic, and Curved p-Adic Worlds

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25768230.svg)](https://doi.org/10.5281/zenodo.25768230)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--2902--7856-A6CE39?logo=orcid)](https://orcid.org/0009-0003-2902-7856)
[![Paper License: CC BY 4.0](https://img.shields.io/badge/Paper-CC%20BY%204.0-lightgrey.svg)](LICENSE-PAPER.txt)
[![Code License: GPL v3](https://img.shields.io/badge/Code-GPLv3-blue.svg)](LICENSE)

**Author:** Ethan Louderback ([ORCID: 0009-0003-2902-7856](https://orcid.org/0009-0003-2902-7856))  
**Zenodo DOI:** [10.5281/zenodo.25768230](https://doi.org/10.5281/zenodo.25768230) ([Zenodo Record](https://zenodo.org/records/25768230))  
**MSC (2020):** Primary 11J86, 11J93, 11S80, 14L05; Secondary 11G05, 11G09, 11R18, 14K05, 20E42, 51E24, 68V20  
**Manuscript PDF:** [`paper/main.pdf`](paper/main.pdf)  
**Parent Research Archive:** [`Elouderb/operator_theory` (`65939e6`)](https://github.com/Elouderb/operator_theory/tree/65939e6)

---

## Abstract

For a commutative algebraic or formal group G equipped with an analytic logarithm log_G, consider the affine-logarithmic curve y + u log_G(y) = S + uL with generic transcendental inputs (S, L) and distinct rational or algebraic rank parameters u_j. We establish a complete, self-contained *Eight-Step Arithmetic-Ceiling Ladder* 0 < 1 < 2 < 3 < 4 < 5 < 6 <= 7 governing the maximum number of non-degenerate algebraic hits (u_j, y_j) across Archimedean, higher-genus Abelian, cyclotomic p-adic, Carlitz function-field, p-adic elliptic, and curved non-Archimedean worlds.

At rungs 0-2, Wustholz's analytic subgroup theorem and Weil-Frobenius simplicity establish sharp complex ceilings 0 (Eisenstein-CM Picard genus-3 Jacobian), 1 (simple genus-2 Jacobian, E_0(C), and cuspidal formal group), and 2 (Archimedean elliptic curves and G_m). At rung 3, Mahler's p-adic Hermite-Lindemann theorem, Strassmann's theorem, Yu's Carlitz submodule theorem, and a unimodular Cayley bridge seal exact sharp ceiling 3 across unramified and tame/cyclotomic p-adic extensions, Carlitz F_2,3((1/T)), and the curved p-adic hyperbolic disk. At rungs 4-5, Frobenius factorizations seal sharp ceiling 4 in Carlitz function fields and a global Rolle bound <= 5 matched by a Golden-Ratio 5-hit witness in Q_5(sqrt5). At rungs 6 and <= 7, Bertrand's p-adic elliptic Schneider-Lang theorem classifies all Kodaira reduction types, realizes universal 6-hit witnesses at p in {7, 11, 13}, and uncovers a 7^-12 Smith Normal Form Haar-measure wall separating 6 from 7. Finally, we develop the underlying Z_p-gyrovector spaces, p-adic Eisenstein trichotomy, and A_2 Bruhat-Tits / Bourdon buildings. Core identities are machine-checked in Lean 4 (625 public theorems across seven modules, zero sorry).

---

## Repository Structure

```text
eight-step-arithmetic-ceiling-ladder/
├── paper/             # Compiled PDF (paper/main.pdf) and complete LaTeX sources
├── verification/      # Deterministic Python verification scripts + run_all.py
├── lean/              # Backing Lean 4 / Mathlib modules (zero sorry, zero custom axioms)
├── LICENSE            # GNU GPL v3.0 (repository and verification scripts)
└── LICENSE-PAPER.txt  # CC-BY-4.0 (manuscript PDF and LaTeX source)
```

### Building the Paper from LaTeX

```bash
cd paper
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## Reproducing Computational Verification

All computer-assisted and numerical checks reported in the paper are reproduced
deterministically by the bundled standalone Python suites:

- `verification/verify_bruhat_tits_a2_building_padic_eisenstein_5d.py`
- `verification/verify_cyclotomic_allk_and_mphi_needles_5d.py`
- `verification/verify_eisenstein_bianchi_picard_ceilings_5d.py`
- `verification/verify_four_world_ceilings_finale_5d.py`
- `verification/verify_nonarchimedean_three_world_ceiling_5d.py`
- `verification/verify_padic_bruhat_tits_drinfeld_gyro_5d.py`
- `verification/verify_roots_of_unity_cyclotomic_multisection_5d.py`

Run the full verification suite with:

```bash
python verification/run_all.py
```

(Requires Python 3.10+ with `mpmath`, `sympy`, and `numpy` as applicable.)

## Backing Lean 4 Modules

- `lean/Hyperops/Paper35PhiPqRadixQuadrupleFusion5D.lean`
- `lean/Hyperops/Paper36LeechCDTDeligneSupergyro5D.lean`
- `lean/Hyperops/Paper37RealComplex7DRoyConjecture5D.lean`

See [`lean/README.md`](lean/README.md) for instructions on building the complete
Lean 4 / Mathlib project at pinned commit `65939e6`.

---

## Licensing

- **Manuscript (`paper/main.pdf` and LaTeX sources):** Licensed under **CC-BY-4.0** (see [`LICENSE-PAPER.txt`](LICENSE-PAPER.txt)).
- **Companion Repository & Verification Code (`verification/`):** Licensed under **GNU GPL v3.0** (see [`LICENSE`](LICENSE)).
- **Lean 4 Modules (`lean/`):** Preserve upstream **Apache-2.0** headers for Mathlib4 compatibility (compatible with GPL-3.0).

---

## Citation

```bibtex
@misc{louderback2026_eight_step_arithmetic_ceiling_ladder,
  author = {Louderback, Ethan},
  title  = {The Eight-Step Arithmetic-Ceiling Ladder: Consecutive Algebraic-Hit Dichotomies Across Archimedean, Cyclotomic, Function-Field, Elliptic, and Curved p-Adic Worlds},
  year   = {2026},
  month  = {dec},
  publisher = {Zenodo},
  doi    = {10.5281/zenodo.25768230},
  url    = {https://github.com/Elouderb/eight-step-arithmetic-ceiling-ladder},
  note   = {Zenodo Preprint (DOI: 10.5281/zenodo.25768230); ORCID: 0009-0003-2902-7856}
}
```
