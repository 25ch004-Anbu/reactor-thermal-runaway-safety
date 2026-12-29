"""Thermal runaway criticality criteria and adiabatic TMR_ad curve."""
from __future__ import annotations

import numpy as np

R_GAS = 8.314462618


def semenov_and_tmr(
    temp_c: float = 95.0, ea_kj_mol: float = 92.0, q0_w_kg: float = 12.0, cp_j_kg_k: float = 1900.0,
    dh_neg_j_mol: float = 120_000.0, c0_mol_m3: float = 2000.0, rho_kg_m3: float = 950.0, ua_v_w_m3_k: float = 350.0,
) -> dict[str, float]:
    t_k = temp_c + 273.15
    dt_ad = dh_neg_j_mol * c0_mol_m3 / (rho_kg_m3 * cp_j_kg_k)
    tmr_ad_s = (cp_j_kg_k * R_GAS * (t_k**2)) / (max(q0_w_kg, 1e-6) * ea_kj_mol * 1000.0)
    q_gen_w_m3 = q0_w_kg * rho_kg_m3
    se = (q_gen_w_m3 * ea_kj_mol * 1000.0) / (ua_v_w_m3_k * R_GAS * (t_k**2))
    return {
        "T_C": temp_c,
        "dT_ad_K": float(dt_ad),
        "TMR_ad_h": float(tmr_ad_s / 3600.0),
        "Semenov_Se": float(se),
        "Se_crit": float(1.0 / np.e),
        "runaway_risk": bool(se >= 1.0 / np.e),
    }
