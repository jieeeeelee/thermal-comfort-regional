"""README 與簡報附錄用的中文圖：讀取 reports/tables/ 的結果表重畫，不重算任何推論。

檔名編號就是 README 的圖號，依資料、RQ1–RQ4、穩健性、溫度偏好、對照資料的順序排列。盒鬚圖、ECDF、QQ 與迴歸線沒有現成的結果表，
依 notebooks/01、07 的定義由 data/processed/rq_analysis.csv 計算，並與結果表核對；探索階段的圖讀取 reports/regional_eda.md。
輸出：reports/figures/readme/*.png。重跑 notebooks 後請一併重跑本程式。
"""
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from lib.schemes import SCHEMES  # noqa: E402

TABLES, OUT = ROOT / "reports/tables", ROOT / "reports/figures/readme"
OUT.mkdir(parents=True, exist_ok=True)

FONTS = ["Microsoft JhengHei", "PingFang TC", "Noto Sans CJK TC", "Noto Sans TC"]
installed = {f.name for f in font_manager.fontManager.ttflist}
font = next((f for f in FONTS if f in installed), None)
if font is None:
    raise SystemExit(f"找不到中文字型，請安裝其中一種：{FONTS}")
plt.rcParams.update({"font.family": [font, "DejaVu Sans"], "font.size": 12, "axes.unicode_minus": False,
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})

NAVY, BLUE, ORANGE, RED, GRAY, BAND = "#1f4e5f", "#3f88a5", "#d9822b", "#b5432a", "#6b7280", "#efebe0"
BANDS = {"Temperate": ("溫帶", NAVY), "Tropical": ("熱帶", ORANGE)}


def table(name, key="latitude"):
    return pd.read_csv(TABLES / key / name)


def save(fig, name):
    fig.savefig(OUT / name, dpi=150, bbox_inches="tight", pad_inches=.15)
    plt.close(fig)


def signed(value, digits=1):
    return f"{value:+.{digits}f}".replace("-", "−")


def forest(rows, name, xlabel, threshold, xlim, digits=1):
    """rows：(標籤, 點估計, 下限, 上限, 顏色)，由上往下畫；沒有 CI 的畫空心點。"""
    fig, ax = plt.subplots(figsize=(9, .62 * len(rows) + 1.3))
    ax.axvspan(-threshold, threshold, color=BAND, zorder=0)
    ax.axvline(0, color="#333", lw=1.2, zorder=1)
    for y, (label, est, low, high, color) in enumerate(rows):
        has_ci = np.isfinite(low)
        if has_ci:
            ax.errorbar(est, y, xerr=[[est - low], [high - est]], color=color, lw=2.2, capsize=5, capthick=2.2)
        ax.plot(est, y, "o", ms=8, color=color, mfc=color if has_ci else "white", mew=2)
        ax.annotate(signed(est, digits), (est, y), xytext=(0, 8), textcoords="offset points", ha="center",
                    color=color, fontsize=12, fontweight="bold")
    ax.set(yticks=range(len(rows)), ylim=(len(rows) - .5, -.75), xlim=xlim)
    ax.set_yticklabels([r[0] for r in rows])
    ax.set_xlabel(xlabel, color=GRAY)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    save(fig, name)


# 圖 3 七級熱感受分布
shares = table("rq1_tsv_shares_24_27.csv").set_index("group") * 100
colors = ["#3b4cc0", "#6f92f3", "#aac7fd", "#dddcdc", "#f7b89c", "#e7745b", "#b40426"]
names = ["−3 冷", "−2 涼", "−1 稍涼", "0 中性", "+1 稍暖", "+2 暖", "+3 熱"]
fig, ax = plt.subplots(figsize=(9, 2.6))
for y, g in enumerate(BANDS):
    left = 0
    for value, color, label in zip(shares.loc[g], colors, names):
        ax.barh(y, value, left=left, color=color, height=.62, label=label if y == 0 else None)
        if value >= 4:
            ax.text(left + value / 2, y, f"{value:.0f}%", ha="center", va="center", fontsize=11,
                    color="white" if color in ("#6f92f3", "#e7745b", "#b40426") else "#222")
        left += value
ax.set(yticks=[0, 1], xlim=(0, 100), ylim=(1.5, -.5))
ax.set_yticklabels([BANDS[g][0] for g in BANDS])
ax.set_xlabel("回答比例（%）", color=GRAY)
ax.legend(ncol=7, loc="upper center", bbox_to_anchor=(.5, -.32), frameon=False, fontsize=10.5,
          handlelength=1, columnspacing=1.2)
save(fig, "03_tsv_distribution.png")

# 圖 5 建築舒適溫度 ECDF（定義同 notebooks/07）
d = pd.read_csv(ROOT / "data/processed/rq_analysis.csv", low_memory=False,
                usecols=["study", "building_id", "latitude_band", "top", "tsv"]).dropna(subset=["top", "tsv"])
b = (d.assign(comfort=d.top - d.tsv / .5).groupby(["latitude_band", "study", "building_id"])
     .comfort.agg(["mean", "size"]).query("size >= 20").reset_index())
expected = table("rq1_building_comfort.csv").set_index("group")
fig, ax = plt.subplots(figsize=(7.5, 4))
ax.axhline(.5, color=GRAY, lw=1, ls="--")
for g, (label, color) in BANDS.items():
    x = np.sort(b.loc[b.latitude_band.eq(g), "mean"])
    median = np.median(x)
    assert len(x) == expected.buildings[g] and np.isclose(median, expected["median_G0.5"][g]), "與 rq1_building_comfort.csv 不符"
    ax.step(x, np.arange(1, len(x) + 1) / len(x), where="post", color=color, lw=2.4, label=f"{label}（{len(x)} 棟）")
    ax.plot([median, median], [0, .5], color=color, lw=1.4, ls="--")
    ax.annotate(f"{median:.1f} °C", (median, .5), xytext=(6, -18), textcoords="offset points", color=color, fontweight="bold")
ax.set(ylim=(0, 1.02), ylabel="累積比例")
ax.set_xlabel("建築舒適溫度（°C）", color=GRAY)
ax.legend(frameon=False, loc="upper left")
save(fig, "05_comfort_ecdf.png")

# 圖 9 相近室溫下的偏暖比例
obs = table("rq2_observed.csv").pivot(index="group", columns="target_C", values="warm_share") * 100
std = table("rq2_standardized.csv").set_index("group")
fig, (left_ax, right_ax) = plt.subplots(1, 2, figsize=(9.5, 2.9), gridspec_kw={"wspace": .32})
left_ax.imshow(obs.loc[list(BANDS)], cmap="YlOrRd", vmin=0, vmax=100, aspect="auto")
for i, g in enumerate(BANDS):
    for j, t in enumerate(obs.columns):
        left_ax.text(j, i, f"{obs.loc[g, t]:.0f}%", ha="center", va="center", fontsize=14)
    row, (label, color) = std.loc[g], BANDS[g]
    est = row.standardized_warm_pct
    right_ax.errorbar(est, i, xerr=[[est - row.ci_low], [row.ci_high - est]], fmt="o", ms=8, color=color, lw=2.2,
                      capsize=5, capthick=2.2)
    right_ax.annotate(f"{est:.1f}%", (est, i), xytext=(0, 9), textcoords="offset points", ha="center", color=color,
                      fontweight="bold")
left_ax.set(xticks=range(len(obs.columns)), yticks=[0, 1])
left_ax.set_xticklabels([f"{t:g} °C" for t in obs.columns])
left_ax.set_title("實際偏暖比例（各溫度 ±0.5 °C）", fontsize=12)
right_ax.set(xlim=(0, 60), ylim=(1.6, -.6), yticks=[0, 1])
right_ax.set_title("室溫標準化後（22–30 °C，95% CI）", fontsize=12)
right_ax.set_xlabel("偏暖比例（%）", color=GRAY)
for ax in (left_ax, right_ax):
    ax.set_yticklabels([BANDS[g][0] for g in BANDS])
    ax.tick_params(axis="y", length=0)
for side in ("left", "bottom"):
    left_ax.spines[side].set_visible(False)
save(fig, "09_warm_share.png")

PP = "熱帶 − 溫帶（百分點）；橫線為 95% CI，底色為 ±5 的實務門檻"
# 圖 11 主結果
rq3 = table("rq3_contrasts.csv").set_index("scope")
forest([(f"{label}\n熱帶 {r.studies_group}、溫帶 {r.studies_reference} 個研究", r.adjusted_pp, r.ci_low, r.ci_high, color)
        for scope, label, color in [("All", "全部建築", NAVY), ("AC", "只看冷氣建築", BLUE), ("NV", "只看自然通風", ORANGE)]
        for r in [rq3.loc[scope]]], "11_adjusted_difference.png", PP, 5, (-38, 10))

# 圖 14 溫度敏感度
slope = table("rq4_slope_differences.csv").set_index("scope")
forest([(label, r.slope_difference, r.ci_low, r.ci_high, color)
        for scope, label, color in [("All modes", "全部建築", NAVY), ("NV only", "只看自然通風", ORANGE)]
        for r in [slope.loc[scope]]], "14_slope_difference.png",
       "每升高 1 °C 的評分增加量，熱帶 − 溫帶；橫線為 95% CI，底色為 ±0.05 的實務門檻", .05, (-.06, .14), 3)

# 圖 18 穩健性
sens = table("sens_outcomes.csv").set_index("outcome")
mixed = table("mixed_models.csv").query("unit == 'pp'").iloc[0]
pick = lambda key: tuple(sens.loc[key, ["adjusted_pp", "ci_low", "ci_high"]])
forest([("主分析\nLogistic Regression", *pick("warm"), NAVY),
        ("混合效果模型", mixed.mixed_estimate, mixed.mixed_ci_low, mixed.mixed_ci_high, BLUE),
        ("只用原始操作溫度", *pick("warm_original_top"), BLUE)], "18_robustness.png", PP, 5, (-38, 10))

# 圖 21 偏暖與想更涼（同一批有填熱偏好的紀錄）
forest([("覺得偏暖", *pick("warm_pref_sample"), NAVY), ("想更涼", *pick("prefer_cooler"), RED)],
       "21_warm_vs_cooler.png", PP, 5, (-38, 10))

# 圖 22 說「稍暖」的人想不想更涼
pref = table("preference_by_sensation.csv", "common").query("scope == '25.5–26.5 °C' and group == '全部'").set_index("sensation")
fig, ax = plt.subplots(figsize=(9, 2.9))
keys = ["稍暖（+1）", "暖（+2）", "熱（+3）"]
for y, k in enumerate(keys):
    left = 0
    for col, label, color, ink in [("cooler_pct", "想更涼", BLUE, "white"), ("no_change_pct", "維持原狀", "#dddcdc", "#222"),
                                   ("warmer_pct", "想更暖", "#e7745b", "white")]:
        v = pref.loc[k, col]
        ax.barh(y, v, left=left, color=color, height=.62, label=label if y == 0 else None)
        if v >= 4:
            ax.text(left + v / 2, y, f"{v:.0f}%", ha="center", va="center", color=ink)
        left += v
ax.set(yticks=range(3), xlim=(0, 100), ylim=(2.5, -.5))
ax.set_yticklabels([f"{k}\n{pref.n[k]:,} 筆" for k in keys])
ax.set_xlabel("回答比例（%）", color=GRAY)
ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.2), frameon=False)
save(fig, "22_preference_by_sensation.png")

# 圖 12 四種分組方案
ZH = {"Asia": "亞洲", "Europe": "歐洲", "Americas": "美洲", "Oceania": "大洋洲", "Africa": "非洲", "Hills": "丘陵",
      "Mountains": "山地", "Plains": "平原", "Temperate": "溫帶", "Tropical": "熱帶", "A": "A 熱帶", "B": "B 乾燥",
      "C": "C 溫帶", "D": "D 冷溫帶"}
zh = lambda g: "".join(ZH[x] for x in g.split(" / "))
rows = []
for key, letter, color in [("continent", "A", NAVY), ("latitude_terrain", "B", ORANGE), ("latitude", "B′", RED),
                           ("climate", "C", BLUE)]:
    for r in table("rq3_contrasts.csv", key).query("scope == 'All'").itertuples():
        rows.append((f"方案 {letter}　{zh(r.group)} − {zh(r.reference)}", r.adjusted_pp, r.ci_low, r.ci_high, color))
forest(rows, "12_four_schemes.png", "第一組 − 參考組（百分點）；橫線為 95% CI，空心點為研究數不足、不報 CI，底色為 ±5 的實務門檻",
       5, (-40, 46))

# ---------------------------------------------------------------- 四種方案並列與其他資料
LETTER = {"continent": "A", "latitude_terrain": "B", "latitude": "B′", "climate": "C"}
TINT = {"continent": NAVY, "latitude_terrain": ORANGE, "latitude": RED, "climate": BLUE}
KEYS = list(LETTER)
full = pd.read_csv(ROOT / "data/processed/rq_analysis.csv", low_memory=False).dropna(subset=["top", "tsv"])
by_scheme = {k: SCHEMES[k].assign(full) for k in KEYS}
GROUPS = [(k, g) for k in KEYS for g in SCHEMES[k].order]
PAIRS = [(k, g, r) for k in KEYS for g, r in SCHEMES[k].contrasts]
group_label = lambda k, g: f"{LETTER[k]}｜{zh(g)}"
pair_label = lambda k, g, r: f"{LETTER[k]}｜{zh(g)} − {zh(r)}"
both = {k: {name: table(name + ".csv", k) for name in
            ("rq1_building_comfort", "rq1_composition", "rq1_tsv_shares_24_27", "rq2_observed", "rq2_standardized",
             "rq3_contrasts", "rq4_slope_differences", "rq4_neutral_temperature", "sens_outcomes", "mixed_models",
             "course_mle_fit", "course_regression_nv")} for k in KEYS}


def rows_axis(ax, entries, labels=True):
    """共用的列軸：各方案之間畫分隔線。entries 的第一個元素是方案代號。"""
    n = len(entries)
    ax.set(ylim=(n - .4, -.6), yticks=range(n))
    ax.set_yticklabels([group_label(*e) if len(e) == 2 else pair_label(*e) for e in entries] if labels else [])
    ax.tick_params(axis="y", length=0, labelleft=labels)
    for i in range(1, n):
        if entries[i][0] != entries[i - 1][0]:
            ax.axhline(i - .5, color="#cbd5d9", lw=.8)
    ax.spines["left"].set_visible(False)


def interval(ax, y, est, low, high, color, text=None):
    has_ci = np.isfinite(low)
    if has_ci:
        ax.plot([low, high], [y, y], color=color, lw=2, solid_capstyle="butt")
    ax.plot(est, y, "o", ms=6.5, color=color, mfc=color if has_ci else "white", mew=1.8)


def contrast_panels(columns, name, xlabel, threshold, figsize=(13, 5.4)):
    """columns：[(標題, {(方案, 組, 參考組): (估計, 下限, 上限)})]，各欄共用同一組比較。"""
    fig, axes = plt.subplots(1, len(columns), figsize=figsize, gridspec_kw={"wspace": .08}, sharex=True)
    for j, (ax, (title, values)) in enumerate(zip(axes, columns)):
        ax.axvspan(-threshold, threshold, color=BAND, zorder=0)
        ax.axvline(0, color="#333", lw=1)
        for y, key in enumerate(PAIRS):
            if key in values:
                interval(ax, y, *values[key], TINT[key[0]])
            else:
                ax.text(0, y, "無資料", color=GRAY, fontsize=9, ha="center", va="center",
                        bbox={"fc": "white", "ec": "none", "pad": 1.5})
        rows_axis(ax, PAIRS, labels=j == 0)
        ax.set_title(title, fontsize=12)
    fig.supxlabel(xlabel, color=GRAY, fontsize=12, y=-.02)
    save(fig, name)


def collect(source, est, low, high, query):
    out = {}
    for k in KEYS:
        for r in both[k][source].query(query).to_dict("records"):
            out[(k, r["group"], r["reference"])] = (r[est], r[low], r[high])
    return out


def box_rows(ax, series):
    box = ax.boxplot(series, positions=range(len(series)), orientation="horizontal", widths=.6, showfliers=False,
                     patch_artist=True, medianprops={"color": "white", "lw": 2}, manage_ticks=False)
    for patch, (k, _) in zip(box["boxes"], GROUPS):
        patch.set(facecolor=TINT[k], edgecolor=TINT[k])


# 圖 1 樣本組成
fig, axes = plt.subplots(1, 2, figsize=(13, 5.4), gridspec_kw={"wspace": .08})
for ax, title, cols in [(axes[0], "空調模式", [("cooling_AC", "冷氣", BLUE), ("cooling_MM", "混合", "#a9c9d6"),
                                         ("cooling_NV", "自然通風", ORANGE), ("cooling_Missing", "未記錄", "#dddcdc")]),
                        (axes[1], "季節", [("season_Hot", "熱季", "#e7745b"), ("season_Cold", "冷季", "#6f92f3"),
                                       ("season_Transition", "過渡季", "#dddcdc")])]:
    for y, (k, g) in enumerate(GROUPS):
        row, left = both[k]["rq1_composition"].set_index("group").loc[g], 0
        for col, label, color in cols:
            v = 100 * row[col]
            ax.barh(y, v, left=left, color=color, height=.7, label=label if y == 0 else None)
            if v >= 9:
                ax.text(left + v / 2, y, f"{v:.0f}", ha="center", va="center", fontsize=9.5,
                        color="#222" if color in ("#a9c9d6", "#dddcdc") else "white")
            left += v
    rows_axis(ax, GROUPS, labels=ax is axes[0])
    ax.set_xlim(0, 100)
    ax.set_title(title, fontsize=12, pad=26)
    ax.set_xlabel("占該組紀錄（%）", color=GRAY)
    ax.legend(ncol=4, loc="lower center", bbox_to_anchor=(.5, .985), frameon=False, fontsize=10, handlelength=1)
save(fig, "01_composition.png")

# 圖 2 室溫與建築舒適溫度（定義同 notebooks/01）
buildings = {}
for k in KEYS:
    b = (by_scheme[k].assign(comfort=lambda f: f.top - f.tsv / .5, abs_lat=lambda f: f.latitude.abs())
         .groupby(["group", "study", "building_id"])
         .agg(comfort=("comfort", "mean"), n=("comfort", "size")).reset_index().query("n >= 20"))
    buildings[k] = b
    check = both[k]["rq1_building_comfort"].set_index("group")["median_G0.5"]
    assert np.allclose(b.groupby("group").comfort.median().reindex(check.index), check, atol=.05), k
fig, axes = plt.subplots(1, 2, figsize=(13, 5.4), gridspec_kw={"wspace": .08}, sharex=True)
for ax, title, series in [
    (axes[0], "受訪當下的室內操作溫度", [by_scheme[k].loc[by_scheme[k].group.eq(g), "top"] for k, g in GROUPS]),
    (axes[1], "建築舒適溫度（Griffiths，G = 0.5）", [buildings[k].loc[buildings[k].group.eq(g), "comfort"] for k, g in GROUPS])]:
    box_rows(ax, series)
    for y, s in enumerate(series):
        ax.text(43.5, y, f"{s.median():.1f}", va="center", ha="right", fontsize=10.5, color=GRAY)
    ax.text(43.5, -.75, "中位數", ha="right", va="bottom", fontsize=10, color=GRAY)
    rows_axis(ax, GROUPS, labels=ax is axes[0])
    ax.set(xlim=(10, 44))
    ax.set_title(title, fontsize=12)
    ax.set_xlabel("°C（盒為中間 50%，白線為中位數，離群值未畫）", color=GRAY)
save(fig, "02_temperature_boxes.png")

# 圖 4 七級熱感受分布
fig, ax = plt.subplots(figsize=(13, 5.4))
for y, (k, g) in enumerate(GROUPS):
    left = 0
    for value, color, label in zip(100 * both[k]["rq1_tsv_shares_24_27"].set_index("group").loc[g], colors, names):
        ax.barh(y, value, left=left, color=color, height=.74, label=label if y == 0 else None)
        if value >= 4:
            ax.text(left + value / 2, y, f"{value:.0f}", ha="center", va="center", fontsize=10,
                    color="white" if color in ("#6f92f3", "#e7745b", "#b40426") else "#222")
        left += value
rows_axis(ax, GROUPS)
ax.set_xlim(0, 100)
ax.set_xlabel("回答比例（%），室溫 24 至未滿 27 °C", color=GRAY)
ax.legend(ncol=7, loc="lower center", bbox_to_anchor=(.5, .99), frameon=False, fontsize=10.5, handlelength=1)
save(fig, "04_tsv_all_schemes.png")

# 圖 10 偏暖比例與室溫標準化
heat = np.array([[100 * both[k]["rq2_observed"].set_index(["group", "target_C"]).warm_share.get((g, t), np.nan)
                  for t in (24, 26, 28)] for k, g in GROUPS])
fig, axes = plt.subplots(1, 2, figsize=(13, 5.4), gridspec_kw={"wspace": .08})
axes[0].imshow(heat, cmap="YlOrRd", vmin=0, vmax=100, aspect="auto")
for (i, j), v in np.ndenumerate(heat):
    axes[0].text(j, i, f"{v:.0f}%", ha="center", va="center", fontsize=10.5)
axes[0].set(xticks=range(3))
axes[0].set_xticklabels(["24 °C", "26 °C", "28 °C"])
axes[0].set_title("實際偏暖比例（各溫度 ±0.5 °C）", fontsize=12)
for y, (k, g) in enumerate(GROUPS):
    r = both[k]["rq2_standardized"].set_index("group").loc[g]
    interval(axes[1], y, r.standardized_warm_pct, r.ci_low, r.ci_high, TINT[k])
axes[1].set_xlim(0, 60)
axes[1].set_title("室溫標準化後（22–30 °C，95% CI；空心點不報 CI）", fontsize=12)
axes[1].set_xlabel("偏暖比例（%）", color=GRAY)
for ax in axes:
    rows_axis(ax, GROUPS, labels=ax is axes[0])
save(fig, "10_warm_share_all_schemes.png")

# 圖 13 分空調模式的調整後差距
NOTE = "第一組 − 參考組（百分點）；橫線為 95% CI，空心點為研究數不足、不報 CI，底色為 ±5 的實務門檻"
contrast_panels([(title, collect("rq3_contrasts", "adjusted_pp", "ci_low", "ci_high", f"scope == '{s}'"))
                 for s, title in [("All", "全部建築"), ("AC", "只看冷氣建築"), ("NV", "只看自然通風")]],
                "13_adjusted_by_cooling.png", NOTE, 5)

# 圖 15 溫度敏感度
contrast_panels([(title, collect("rq4_slope_differences", "slope_difference", "ci_low", "ci_high", f"scope == '{s}'"))
                 for s, title in [("All modes", "全部建築"), ("NV only", "只看自然通風")]],
                "15_slopes_all_schemes.png",
                "每升高 1 °C 的評分增加量，第一組 − 參考組；橫線為 95% CI，空心點不報 CI，底色為 ±0.05 的實務門檻", .05)

# 圖 17 中性溫度
fig, axes = plt.subplots(1, 3, figsize=(13, 5.4), gridspec_kw={"wspace": .08}, sharex=True)
for j, (ax, mode, title) in enumerate(zip(axes, ("AC", "MM", "NV"), ("冷氣", "混合", "自然通風"))):
    for y, (k, g) in enumerate(GROUPS):
        r = both[k]["rq4_neutral_temperature"].query("group == @g and cooling == @mode")
        if len(r) and np.isfinite(r.neutral_C.iloc[0]):
            interval(ax, y, *r[["neutral_C", "neutral_ci_low", "neutral_ci_high"]].iloc[0], TINT[k])
        else:
            ax.text(23, y, "未估計" if len(r) else "無資料", color=GRAY, fontsize=9, ha="center", va="center")
    rows_axis(ax, GROUPS, labels=j == 0)
    ax.set_title(title, fontsize=12)
fig.supxlabel("中性溫度（°C，平均評分為 0 的室溫）；橫線為 95% CI，空心點為研究數不足、不報 CI", color=GRAY, fontsize=12, y=-.02)
save(fig, "17_neutral_temperature.png")

# 圖 6 ECDF、圖 7 QQ（定義同 notebooks/07）
PALETTE = {"continent": dict(zip(SCHEMES["continent"].order, [NAVY, BLUE, ORANGE, RED, GRAY])),
           "latitude_terrain": {g: (NAVY if g.startswith("Temperate") else ORANGE) for g in SCHEMES["latitude_terrain"].order},
           "latitude": {"Temperate": NAVY, "Tropical": ORANGE},
           "climate": dict(zip(SCHEMES["climate"].order, [NAVY, ORANGE, RED, BLUE]))}
DASH = {"Hills": "-", "Mountains": "--", "Plains": ":"}
style = lambda k, g: {"color": PALETTE[k][g], "ls": DASH[g.split(" / ")[1]] if " / " in g else "-"}
fig, axes = plt.subplots(1, 4, figsize=(13, 4.4), gridspec_kw={"wspace": .08}, sharey=True, sharex=True)
for ax, k in zip(axes, KEYS):
    for g in SCHEMES[k].order:
        x = np.sort(buildings[k].loc[buildings[k].group.eq(g), "comfort"])
        ax.step(x, np.arange(1, len(x) + 1) / len(x), where="post", lw=2, label=f"{zh(g)}（{len(x)}）", **style(k, g))
    ax.axhline(.5, color=GRAY, lw=.8, ls="--")
    ax.legend(frameon=False, fontsize=9, loc="upper left", handlelength=1.6)
    ax.set_title(f"方案 {LETTER[k]}", fontsize=12)
    ax.set(xlim=(4, 33), ylim=(0, 1.02))
axes[0].set_ylabel("累積比例")
fig.supxlabel("建築舒適溫度（°C）；括號為建築數", color=GRAY, fontsize=12, y=-.04)
save(fig, "06_ecdf_all_schemes.png")

DISTS = {"Normal": ("常態", stats.norm, {}), "Lognormal": ("對數常態", stats.lognorm, {"floc": 0}), "Gamma": ("Gamma", stats.gamma, {"floc": 0})}
fitted = [(k, g) for k, g in GROUPS if g in set(both[k]["course_mle_fit"].group)]
cols = int(np.ceil(len(fitted) / 2))
fig, axes = plt.subplots(2, cols, figsize=(13, 5), gridspec_kw={"wspace": .3, "hspace": .42})
for ax in axes.flat[len(fitted):]:
    ax.axis("off")
for ax, (k, g) in zip(axes.flat, fitted):
    best = both[k]["course_mle_fit"].query("group == @g").sort_values("AIC").iloc[0]
    label, dist, fixed = DISTS[best.distribution]
    x = np.sort(buildings[k].loc[buildings[k].group.eq(g), "comfort"].to_numpy())
    params = dist.fit(x, **fixed)
    assert np.isclose(dist.logpdf(x, *params).sum(), best.loglik, atol=.05), (k, g)
    q = dist.ppf((np.arange(1, len(x) + 1) - .5) / len(x), *params)
    lims = [min(q.min(), x.min()), max(q.max(), x.max())]
    ax.plot(lims, lims, color=GRAY, lw=1)
    ax.scatter(q, x, s=7, color=TINT[k])
    ax.set_title(f"{group_label(k, g)}\n{label}", fontsize=10)
    ax.tick_params(labelsize=8.5)
    ax.locator_params(nbins=4)
fig.supxlabel("理論分位數（°C）", color=GRAY, fontsize=12, y=.01)
fig.supylabel("實際分位數（°C）", color=GRAY, fontsize=12, x=.08)
save(fig, "07_qq_fit.png")

# 圖 16 自然通風建築的簡單迴歸
fig, axes = plt.subplots(1, 4, figsize=(13, 4.4), gridspec_kw={"wspace": .08}, sharey=True, sharex=True)
for ax, k in zip(axes, KEYS):
    nv = by_scheme[k].query("cooling == 'NV'")
    reference = both[k]["course_regression_nv"].set_index("group")
    for g in [g for g in SCHEMES[k].order if g in reference.index]:
        part = nv.loc[nv.group.eq(g)]
        fit = stats.linregress(part.top, part.tsv)
        assert np.isclose(fit.slope, reference.slope[g]), (k, g)
        grid = np.linspace(*np.percentile(part.top, [2.5, 97.5]), 2)
        ax.plot(grid, fit.intercept + fit.slope * grid, lw=2.2, label=f"{zh(g)}（{fit.slope:.2f}）", **style(k, g))
    ax.axhline(0, color=GRAY, lw=.8)
    ax.legend(frameon=False, fontsize=9, loc="upper left", handlelength=1.6)
    ax.set_title(f"方案 {LETTER[k]}", fontsize=12)
    ax.set_ylim(-2, 2.9)
axes[0].set_ylabel("平均熱感受評分")
fig.supxlabel("室內操作溫度（°C）；括號為每升高 1 °C 的評分增加量，線畫在各組中間 95% 的室溫範圍", color=GRAY, fontsize=12, y=-.04)
save(fig, "16_nv_regression.png")

# 圖 8 舒適溫度與緯度、室外溫度
every = (full.assign(comfort=full.top - full.tsv / .5, abs_lat=full.latitude.abs()).groupby(["study", "building_id"])
         .agg(comfort=("comfort", "mean"), n=("comfort", "size"), abs_lat=("abs_lat", "mean"), t_mot=("t_mot_isd", "mean"))
         .reset_index().query("n >= 20"))
means = every.groupby("study")[["comfort", "abs_lat", "t_mot"]].mean()
corr = table("course_correlations.csv", "common").query("level == '研究'").set_index("variable")
fig, axes = plt.subplots(1, 2, figsize=(13, 4.6), gridspec_kw={"wspace": .08}, sharey=True)
for ax, var, key, label in [(axes[0], "abs_lat", "|緯度|", "緯度（絕對值，°）"), (axes[1], "t_mot", "室外滑動平均溫度", "室外滑動平均溫度（°C）")]:
    ax.scatter(every[var], every.comfort, s=10, alpha=.35, color="#8aa9c1", label="建築")
    ax.scatter(means[var], means.comfort, s=42, color=NAVY, label="研究平均")
    r = corr.loc[key]
    pair = means[["comfort", var]].dropna()
    assert len(pair) == r.n and np.isclose(pair.corr().iloc[0, 1], r.pearson_r), key
    ax.set_title(f"研究層級 r = {signed(r.pearson_r, 2)} [{signed(r.fisher_low, 2)}, {signed(r.fisher_high, 2)}]，{r.n:.0f} 個研究", fontsize=12)
    ax.set_xlabel(label, color=GRAY)
axes[0].set_ylabel("建築舒適溫度（°C）")
axes[0].legend(frameon=False)
save(fig, "08_correlations.png")

# 圖 20 換樣本或換結果變數
contrast_panels([(title, collect("sens_outcomes", "adjusted_pp", "ci_low", "ci_high", f"outcome == '{o}'"))
                 for o, title in [("warm", "主分析\n評分 ≥ +1"), ("warm_original_top", "只用原始\n操作溫度"),
                                  ("warm_pref_sample", "評分 ≥ +1\n有填偏好者"), ("hot", "評分 ≥ +2"), ("prefer_cooler", "想更涼")]],
                "20_sensitivity_outcomes.png", NOTE, 5)

# 圖 19 混合模型與 Bootstrap
fig, axes = plt.subplots(1, 3, figsize=(13, 5.8), gridspec_kw={"wspace": .08})
for j, (ax, model, title) in enumerate(zip(axes, ("TSV 差（線性混合）", "偏暖機率差（線性機率混合）", "斜率差（隨機截距＋斜率）"),
                                           ("熱感受評分差", "偏暖機率差（百分點）", "斜率差（每 °C）"))):
    boot, mix = (collect("mixed_models", f"{s}_estimate", f"{s}_ci_low", f"{s}_ci_high", f"model == '{model}'")
                 for s in ("bootstrap", "mixed"))
    ax.axvline(0, color="#333", lw=1)
    for y, key in enumerate(PAIRS):
        interval(ax, y - .17, *boot[key], NAVY)
        interval(ax, y + .17, *mix[key], ORANGE)
    rows_axis(ax, PAIRS, labels=j == 0)
    ax.set_title(title, fontsize=12)
for color, label in [(NAVY, "主分析（研究層級 Bootstrap）"), (ORANGE, "混合效果模型")]:
    axes[1].plot([], [], "o-", color=color, label=label)
fig.legend(*axes[1].get_legend_handles_labels(), ncol=2, loc="upper center", bbox_to_anchor=(.5, 1.0), frameon=False)
fig.supxlabel("第一組 − 參考組；橫線為 95% CI，空心點不報 CI", color=GRAY, fontsize=12, y=.01)
save(fig, "19_mixed_vs_bootstrap.png")

# 圖 23 中國資料的同溫對照
china = pd.read_csv(ROOT / "data/processed/china_profile.csv").query("temperature_band != 'All'")
others = full.loc[~full.country.str.strip().str.lower().eq("china")]
series = [("中國資料庫", BLUE, china.query("data_class == 'All' and dataset.str.startswith('Chinese')").warm_share * 100),
          ("ASHRAE 的中國樣本", "#a9c9d6", china.query("dataset.str.startswith('ASHRAE')").warm_share * 100),
          ("ASHRAE 其他國家", ORANGE, [100 * others.loc[others.top.ge(t - .5) & others.top.lt(t + .5), "tsv"].ge(1).mean() for t in (24, 26, 28)])]
classes = [(f"Class {c}", china.query("data_class == @c").warm_share * 100) for c in ("I", "II", "III")]
fig, axes = plt.subplots(1, 2, figsize=(13, 4.4), gridspec_kw={"wspace": .08}, sharey=True)
for ax, data in [(axes[0], series), (axes[1], [(n, c, v) for (n, v), c in zip(classes, ["#1f4e5f", "#3f88a5", "#a9c9d6"])])]:
    for i, (label, color, values) in enumerate(data):
        bars = ax.bar(np.arange(3) + (i - 1) * .27, values, width=.25, color=color, label=label)
        ax.bar_label(bars, fmt="%.1f", fontsize=10.5, padding=2)
    ax.set(xticks=range(3), ylim=(0, 58))
    ax.set_xticklabels(["24 °C", "26 °C", "28 °C"])
    ax.legend(frameon=False, ncol=3, loc="upper left", fontsize=9.5, handlelength=1.2, columnspacing=1)
axes[0].set_title("兩個資料庫比較", fontsize=12)
axes[1].set_title("中國資料庫內，依資料等級", fontsize=12)
axes[0].set_ylabel("偏暖比例（%）")
save(fig, "23_china.png")

# 圖 24、25 探索階段：讀取 regional_eda.md 的表
eda = (ROOT / "reports/regional_eda.md").read_text(encoding="utf-8")


def eda_table(heading):
    block = re.search(r"((?:^\|.*\n)+)", eda[eda.index(heading):], re.M).group(1).strip().splitlines()
    cells = [[c.strip() for c in line.strip("|").split("|")] for line in block]
    return pd.DataFrame(cells[2:], columns=cells[0]).apply(lambda s: pd.to_numeric(s, errors="coerce").where(lambda v: v.notna(), s))


REGION = {"亞洲": NAVY, "歐洲": BLUE, "美洲": ORANGE, "大洋洲": RED, "非洲": GRAY}
fig, axes = plt.subplots(1, 3, figsize=(13, 4.6), gridspec_kw={"wspace": .42, "width_ratios": [1, 1.1, 1.1]})
importance = eda_table("## 4. 哪些因子最影響熱感受？").iloc[::-1]
bars = axes[0].barh(importance.iloc[:, 0], importance.iloc[:, 1].astype(float), color=[
    NAVY if n in ("室內操作溫度", "地區") else "#a9c9d6" for n in importance.iloc[:, 0]])
axes[0].bar_label(bars, fmt="%.3f", fontsize=10, padding=2)
axes[0].set_xlim(0, .145)
axes[0].set_title("各因子的重要性（拿掉後 R² 下降）", fontsize=12)
bins = eda_table("### 2.3").set_index("tbin")
for region, color in REGION.items():
    axes[1].plot([b.strip("(]").replace(", ", "–") for b in bins.index], bins[region].astype(float), "o-", color=color, label=region, ms=5)
axes[1].tick_params(axis="x", labelrotation=45)
axes[1].legend(frameon=False, fontsize=10)
axes[1].set_title("各溫度區間的偏暖比例（%）", fontsize=12)
axes[1].set_xlabel("室溫（°C）", color=GRAY)
seven = eda_table("### 2.2").set_index("region").loc[list(REGION)]
left = np.zeros(len(seven))
for col, color, label in zip(seven.columns, colors, names):
    axes[2].barh(seven.index, seven[col].astype(float), left=left, color=color, label=label.split()[0])
    left += seven[col].astype(float).to_numpy()
axes[2].invert_yaxis()
axes[2].set_xlim(0, 100)
axes[2].set_title("24–27 °C 的七級分布（%）", fontsize=12)
axes[2].legend(frameon=False, ncol=7, fontsize=8.5, loc="upper center", bbox_to_anchor=(.5, -.1), handlelength=.8, columnspacing=.8)
save(fig, "24_eda_factors.png")

fig, axes = plt.subplots(1, 3, figsize=(13, 4.8), gridspec_kw={"wspace": .4})
sets = eda_table("## 6. 三套資料對照")
values = [(f"{r.資料.replace('Chinese', '中國')} {r.地區.replace('中國(CN)', '')}".strip(), float(r["偏暖%"]), r.資料) for _, r in sets.iterrows()]
bars = axes[0].barh([v[0] for v in values], [v[1] for v in values],
                    color=[{"ASHRAE": NAVY, "Chinese": ORANGE, "Scales": BLUE}[v[2]] for v in values])
axes[0].bar_label(bars, fmt="%.0f", fontsize=10, padding=2)
axes[0].invert_yaxis()
axes[0].set_title("三套資料：24–27 °C 的偏暖比例（%）", fontsize=12)
decades = eda_table("## 5. 年份")
COUNTRY = {"australia": ("澳洲", NAVY), "uk": ("英國", BLUE), "usa": ("美國", ORANGE), "indonesia": ("印尼", RED)}
for c, (label, color) in COUNTRY.items():
    part = decades.loc[decades["國家"].eq(c)]
    axes[1].plot(part["年代"].astype(int), part["TSV=0 的室溫"].astype(float), "o-", color=color, label=label)
axes[1].set(xticks=[1980, 1990, 2000, 2010], ylim=(19, 29.5))
axes[1].legend(frameon=False, ncol=2, loc="upper left")
axes[1].set_title("各年代評分為 0 的室溫（°C）", fontsize=12)
words = eda_table("## 7. 另一種解釋").set_index("SurvLng")
LANGUAGE = {"en": "英文", "zh": "簡中", "de": "德文", "tw": "繁中", "fr": "法文", "it": "義大利文", "pt": "葡萄牙文", "ja": "日文",
            "fa": "波斯文", "ar": "阿拉伯文"}
for y, code in enumerate(LANGUAGE):
    for col, color in [("中性位置", GRAY), ("微暖位置", ORANGE), ("暖位置", RED)]:
        axes[2].plot(float(words.loc[code, col]), y, "o", color=color, ms=7, label=col.replace("位置", "").replace("微", "稍") if y == 0 else None)
axes[2].set(yticks=range(len(LANGUAGE)), xlim=(40, 90))
axes[2].set_yticklabels(LANGUAGE.values())
axes[2].invert_yaxis()
axes[2].legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(.5, -.06), fontsize=10)
axes[2].set_title("各語言把字詞放在 0–100 尺上的位置", fontsize=12)
save(fig, "25_eda_other_data.png")
print(*sorted(p.name for p in OUT.glob("*.png")), sep="\n")
