"""覺得「稍暖」的人，有多少人想更涼？（期末簡報第二個問題的描述統計）

樣本：有填答熱偏好的紀錄。95% CI 以研究為單位重抽樣（B = 2,000，固定種子）。
輸出：reports/tables/common/preference_by_sensation.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
B, SEED = 2000, 20261203

d = pd.read_csv(ROOT / "data/processed/rq_analysis.csv", low_memory=False,
                usecols=["study", "latitude_band", "top", "tsv", "thermal_preference"])
d = d.dropna(subset=["thermal_preference"])
# 非整數投票以四捨五入歸入最近的一級；「稍暖」為 [+1, +1.5)，與 TSV ≥ +1 的偏暖定義一致
levels = {"偏冷或中性（TSV < +1）": d.tsv < 1, "稍暖（+1）": d.tsv.ge(1) & d.tsv.lt(1.5),
          "暖（+2）": d.tsv.ge(1.5) & d.tsv.lt(2.5), "熱（+3）": d.tsv.ge(2.5)}
scopes = {"25.5–26.5 °C": d.top.between(25.5, 26.5), "全部室溫": pd.Series(True, index=d.index)}
groups = {"全部": pd.Series(True, index=d.index), "熱帶": d.latitude_band.eq("Tropical"),
          "溫帶": d.latitude_band.eq("Temperate")}

rows = []
for scope, in_scope in scopes.items():
    for group, in_group in groups.items():
        for level, in_level in levels.items():
            x = d[in_scope & in_group & in_level]
            counts = pd.crosstab(x.study, x.thermal_preference).reindex(
                columns=["cooler", "no change", "warmer"], fill_value=0).to_numpy(float)
            k = len(counts)
            weights = np.random.default_rng(SEED).multinomial(k, np.full(k, 1 / k), size=B)
            totals = weights @ counts
            low, high = np.percentile(100 * totals[:, 0] / totals.sum(axis=1), [2.5, 97.5])
            share = 100 * counts.sum(axis=0) / counts.sum()
            rows.append({"scope": scope, "group": group, "sensation": level, "n": int(counts.sum()), "studies": k,
                         "cooler_pct": share[0], "cooler_ci_low": low, "cooler_ci_high": high,
                         "no_change_pct": share[1], "warmer_pct": share[2]})
out = pd.DataFrame(rows)
out.to_csv(ROOT / "reports/tables/common/preference_by_sensation.csv", index=False, encoding="utf-8")
print(out.round(1).to_string())
