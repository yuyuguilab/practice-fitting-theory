**English** | [简体中文](README.zh-CN.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23391808.svg)](https://doi.org/10.5281/zenodo.23391808)

# Fitting the Practice, Not the Works: A Human-Referential Theory of AGI

**Yugui Yu** (YYG Strategy Lab)

**[Read the paper (PDF)](paper.pdf) · [中文版论文](paper_zh.pdf) · [LaTeX source](paper.tex) · [Figures](figures/)**

This repository states the **human-referential fitting theory of AGI** (AGI 人本拟合论) and its first empirical audit. *Fitting the Practice, Not the Works* states the theory:

The object of fitting is not humanity's works but its practice — the full spectrum and the full course of human experience; **the stock has a wall; the flow does not.**

Three connected claims:

1. **Concept** — AGI is a philosophical concept: as long as "generality" is referenced to the open set of human practice, it cannot be reduced to a technical specification.
2. **Implementation** — the means of AGI is *practice-fitting* (the regenerating flow: telemetry, interaction, failure, repair), not *corpus-fitting* (the finite stock of accumulated works bounded by the data wall). The latter is the first stage and permanent substrate of the former: the stock is a projection of practice, and the wall bounds its future without negating its past.
3. **Position** — AGI should be built and governed as an **augmentative tool, not a new subject**: fitting is the means, augmenting humans is the end.

## The evidence map in numbers

To make the theory auditable, we coded a purposefully sampled corpus of **N = 80 works** on two stance axes (descriptive A1 / normative A2) and eight fitting-object dimensions (D1–D8, each E=explicit / I=implicit / −):

| Finding | Number |
|---|---|
| Experience-type axis (success/failure × expert/novice × typical/marginal) **explicitly treated** | **0/80** (95% CI [0.0%, 4.5%]) |
| Same axis *touched implicitly* (single cells only) | 9/80 |
| Practice-as-flow explicit | 2/80 — both from 2026 |
| Works-as-stock explicit, continuously from 2022 | 6/80 |
| Works taking an augmentation stance | 10/80 (66 take no normative stance) |
| Absence-search (8 query families × 3 engines) D8-E hits | 0 |

The one-line result: **the topic is touched; the axis is never named.**

This paper builds on a prior empirical audit: [Success Provides Direction, Failure Provides Precision (DOI 10.5281/zenodo.23355929)](https://doi.org/10.5281/zenodo.23355929). The engineering methodology for practice-flow data is the companion paper *Fitting the Practice: A Data Methodology for Frontier Model Training* ([GitHub: practice-fitting-methodology](https://github.com/yuyuguilab/practice-fitting-methodology)).

## Build

```bash
tectonic paper.tex      # English edition
tectonic paper_zh.tex   # Chinese edition
```

Requires [tectonic](https://tectonic-typesetting.dev/). The first run downloads the CTAN bundle over the network; later builds work offline with `tectonic --only-cached`.

## Contents

```
paper.pdf / paper_zh.pdf / paper.tex / paper_zh.tex   # both editions (compiled + source)
references.bib / references_zh.bib  # 122 numbered references (same works, same order in both editions)
paper.bbl                           # Compiled bibliography of the English edition
figures/                            # Fig 1 theory framework, Fig 2 evidence map,
                                    # Fig 3 stance x dimension heatmap (PNG at 300 dpi + vector PDF)
docs-codebook.md                    # Codebook: A1/A2 + D1-D8 + E/I modality, rules R1-R5, CR1-CR6
analysis/coding_data.py             # All 80 coded records + reproducible tables/figures
analysis/corpus_v1.csv              # Full coded corpus (80 works x 24 fields)
analysis/tables/                    # Table CSVs incl. supplement S1 (concurrent-work row)
analysis/kappa_recoding_v1.json     # Second coder's decisions for the 16 re-coded works
analysis/kappa_recoding_compute.py  # Cohen's kappa, pooled families, every disagreement
```

## Reproduce

```bash
python3 analysis/coding_data.py    # regenerates all tables + figures from embedded coding records
tectonic paper.tex                 # rebuild the English PDF
tectonic paper_zh.tex              # rebuild the Chinese PDF
```

Every coding decision in `analysis/coding_data.py` carries its supporting quotation, source URL, and confidence tier. All claims are bounded to the corpus ("within this corpus"); the map is a purposeful sample, not a population inference. Cohen's κ from a 20% stratified blind re-coding: **0.731 overall** (pre-registered threshold 0.70). The two stance axes pool to 0.778 and the principal result's dimension D8 reaches 0.765, with the D8-explicit count matching the original (0/16); the eight dimension axes pool to 0.483, so the dimension counts other than D8 are the work of one coder with moderate corroboration. Data: `analysis/kappa_recoding_v1.json`; script: `analysis/kappa_recoding_compute.py`.

## Cite

```bibtex
@article{yu2026practicefitting,
  title   = {Fitting the Practice, Not the Works: A Human-Referential Theory of AGI},
  author  = {Yugui Yu},
  journal = {Zenodo},
  year    = {2026},
  doi     = {10.5281/zenodo.23391808},
  url     = {https://doi.org/10.5281/zenodo.23391808}
}
```

## License

- **Code** (`analysis/`): MIT
- **Manuscript, codebook, figures, and coding data**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Contact

Yugui Yu · YYG Strategy Lab · they4897@gmail.com
