# `K-03` — Thermal Runaway Screening Simulator (Semenov, Frank-Kamenetskii, $TMR_{ad}$ & DIERS Venting)

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Process Safety & Risk | **Tier:** Advanced | **Priority Score:** 8.76/10 (Rank #7)  
> **Contribution Class:** `Standard Implementation (Stoessel/DIERS)` | **Data Provenance:** `standard_safety_equations`

## Engineering Problem
Exothermic batch/semi-batch reactor runaways (historically responsible for Bhopal, Seveso, and numerous Indian pharma/fine-chemical explosions) occur when heat generation grows exponentially while cooling grows linearly, leaving operators insufficient Time to Maximum Rate ($TMR_{ad}$) to intervene.

## Scope & Implementation Summary
Batch reactor thermal-runaway safety screening implementing Semenov number (Se_crit = 1/e), Frank-Kamenetskii (δ_crit), Adiabatic Temperature Rise (ΔT_ad), Time to Maximum Rate (TMR_ad), and DIERS venting area check.

## Mathematical Model & Governing Equations
- Semenov: $Se = \frac{V (-\Delta H_r) r(T_a) E_a}{U A R T_a^2}$ (critical $Se_{crit} = e^{-1} \approx 0.3679$)
- $\Delta T_{ad} = \frac{(-\Delta H_r) C_{A0}}{\rho C_p}$, $TMR_{ad} = \frac{C_p R T_0^2}{q_0 E_a}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/reactor-thermal-runaway-safety.git
cd reactor-thermal-runaway-safety
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m runaway_safety.cli --out-dir results
```

## Repository Layout
```text
reactor-thermal-runaway-safety/
├── src/runaway_safety/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Stoessel, F. (2020). *Thermal Safety of Chemical Processes* (2nd ed.). Wiley-VCH.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/reactor-thermal-runaway-safety`.
