import pytest

from runaway_safety.runaway import semenov_and_tmr


def test_semenov_crit_and_tmr_trend():
    r_lo = semenov_and_tmr(80.0, q0_w_kg=2.0)
    r_hi = semenov_and_tmr(120.0, q0_w_kg=40.0)
    assert r_lo["Se_crit"] == pytest.approx(0.36788, abs=1e-4)
    assert r_hi["TMR_ad_h"] < r_lo["TMR_ad_h"]
    assert r_hi["runaway_risk"] is True
