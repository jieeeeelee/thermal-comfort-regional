"""補充試算：主分析沒有放入的衣著、風速、濕度與代謝率，加進去後地區差還在嗎？

做法與 RQ3 的全部建築相同，只用四個變數都有紀錄的樣本，比較「不加」與「加入」兩個模型。
輸出（reports/tables/common/）：
  covariate_check.csv           四種分組方案的調整後差距
  covariate_summary.csv         四個變數的缺值比例，與 25.5–26.5 °C 的中位數
  acceptability_by_sensation.csv  25.5–26.5 °C 各級熱感受中，覺得室溫可接受的比例
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(name, "2")

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from lib.adjusted import adjusted_contrasts
from lib.schemes import SCHEMES

OUT = ROOT / "reports/tables/common"
EXTRA = ("clo", "vel", "rh", "met")
UPPER = {"clo": 2.5, "vel": 2.0, "met": 4.0}  # 少數極端值截到上限，避免主導係數


def load() -> pd.DataFrame:
    raw = pd.read_csv(ROOT / "data/raw/ashrae/db_measurements_v2.1.0.csv.gz", usecols=["record_id", *EXTRA])
    d = pd.read_csv(ROOT / "data/processed/rq_analysis.csv", low_memory=False)
    return d.merge(raw, on="record_id", how="left", validate="1:1")


def complete_cases(d: pd.DataFrame) -> pd.DataFrame:
    d = d.dropna(subset=["top", "tsv", "season", "cooling", "building_type", "study", *EXTRA]).copy()
    d["tc"], d["warm"] = d.top - 25, (d.tsv >= 1).astype(float)
    for column, limit in UPPER.items():
        d[column] = d[column].clip(upper=limit)
    return d


def run(task: tuple[str, tuple[str, ...]]) -> list[dict]:
    key, extra = task
    rows = adjusted_contrasts(SCHEMES[key].assign(complete_cases(load())), SCHEMES[key], "All", with_tsv=False, extra=extra)
    return [{"model": "加入衣著、風速、濕度、代謝率" if extra else "同一批樣本，不加", **row} for row in rows]


def main() -> None:
    d = load()
    near26 = d[d.top.between(25.5, 26.5)]
    summary = pd.concat([d[list(EXTRA)].isna().mean().mul(100).rename("missing_pct"),
                         near26.groupby("latitude_band")[list(EXTRA)].median().T.add_prefix("median_26C_")], axis=1)
    summary.rename_axis("variable").reset_index().to_csv(OUT / "covariate_summary.csv", index=False, encoding="utf-8")

    a = near26.dropna(subset=["thermal_acceptability"]).assign(
        sensation=lambda x: pd.cut(x.tsv, [-3.1, 1, 1.5, 2.5, 3.1], right=False,
                                   labels=["偏冷或中性（TSV < +1）", "稍暖（+1）", "暖（+2）", "熱（+3）"]),
        acceptable=lambda x: x.thermal_acceptability.eq("acceptable"))
    accept = a.groupby("sensation", observed=True).agg(n=("acceptable", "size"), studies=("study", "nunique"),
                                                       acceptable_pct=("acceptable", lambda x: 100 * x.mean()))
    accept.reset_index().to_csv(OUT / "acceptability_by_sensation.csv", index=False, encoding="utf-8")

    with ProcessPoolExecutor(max_workers=4) as pool:
        rows = [r for part in pool.map(run, [(k, e) for k in SCHEMES for e in ((), EXTRA)]) for r in part]
    out = pd.DataFrame(rows)
    out.to_csv(OUT / "covariate_check.csv", index=False, encoding="utf-8")
    print(summary.round(2).to_string(), accept.round(1).to_string(), sep="\n\n")
    print(out[["scheme", "model", "group", "reference", "n_group", "n_reference", "studies_group", "studies_reference",
               "adjusted_pp", "ci_low", "ci_high", "judgement_pp"]].round(1).to_string())


if __name__ == "__main__":
    main()
