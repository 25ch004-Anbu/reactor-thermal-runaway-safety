from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from runaway_safety.runaway import semenov_and_tmr


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ts = np.linspace(60, 140, 40)
    tmrs = []
    for t in ts:
        q = 12.0 * np.exp(-92000.0 / 8.314 * (1.0 / (t + 273.15) - 1.0 / 368.15))
        tmrs.append(semenov_and_tmr(temp_c=float(t), q0_w_kg=float(q))["TMR_ad_h"])
    plt.figure(figsize=(8.6, 4.4), dpi=180)
    plt.semilogy(ts, tmrs, lw=2, color="#dc2626", label="TMR_ad (hours)")
    plt.axhline(24.0, color="#eab308", ls="--", label="24 h Caution Threshold")
    plt.axhline(8.0, color="#7f1d1d", ls=":", label="8 h High Severity")
    plt.xlabel("Initial Temperature T₀ (°C)")
    plt.ylabel("TMR_ad (hours)")
    plt.title("Adiabatic Time to Maximum Rate (Stoessel Screening)")
    plt.legend(fontsize=8)
    plt.grid(alpha=0.25, which="both")
    plt.tight_layout()
    plt.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close()
    base = semenov_and_tmr()
    (out_dir / "summary.json").write_text(json.dumps({"project_id": "K-03", "data_origin": "standard_safety_equations", "baseline": base}, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# K-03 Verification Report\n\n- **ΔT_ad:** {base['dT_ad_K']:.1f} K | **TMR_ad @ 95°C:** {base['TMR_ad_h']:.2f} h\n- **Semenov Se:** {base['Semenov_Se']:.3f} vs crit {base['Se_crit']:.3f} (runaway_risk={base['runaway_risk']})\n", encoding="utf-8")


if __name__ == "__main__":
    main()
