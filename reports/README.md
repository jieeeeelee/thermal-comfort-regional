# 分析結果與 Word 報告

> **結論**：同樣的室溫，不同地區的人回報偏暖的機率不同；控制季節、建築用途與空調模式後，差異仍然存在。但換成「想更涼」後資料不足以判斷，所以目前**不能**推論各地區需要不同的冷氣設定溫度。

本頁收錄每個比較的完整數字，以及每張圖的問題、方法與結果，供組員查數字、寫報告與重跑。研究動機、資料說明、較完整的圖表解讀與討論見[專案 README](../README.md)，兩頁的圖號相同。

## 1. 從哪裡看起

| 想找什麼 | 看哪裡 |
|---|---|
| 完整報告 | [thermal_comfort_RQ1-RQ4.docx](thermal_comfort_RQ1-RQ4.docx) |
| 各組是什麼、有多少研究 | [2. 分組方案](#2-分組方案) |
| 怎麼讀表、怎麼判讀 | [3. 共同規則與讀表方式](#3-共同規則與讀表方式) |
| 某個研究問題的完整數字與圖 | [4. 結果](#4-結果)：[RQ1](#41-rq1熱感受與舒適溫度的分布)、[RQ2](#42-rq2室溫相同時的偏暖機率)、[RQ3](#43-rq3控制其他因子後的地區差)、[RQ4](#44-rq4溫度敏感度與中性溫度)、[穩健性](#45-穩健性)、[溫度偏好](#46-覺得偏暖等於想降溫嗎)、[對照與探索](#47-對照資料與探索階段) |
| 最終報告選哪個方案當主體 | [5. 選擇主體方案](#5-選擇主體方案) |
| 重跑分析或修改 Word 報告 | [6. 如何重跑與產生 Word 報告](#6-如何重跑與產生-word-報告) |
| 公式與選擇理由 | [methodology.md](../docs/methodology.md) |

結果表在 `tables/<方案代號>/`，notebook 的原始圖在 `figures/<方案代號>/`，與方案無關的在 `common/`，中文圖在 `figures/readme/`。[data_inventory.md](data_inventory.md) 與 [regional_eda.md](regional_eda.md) 是探索階段的報告，樣本為 41,846 筆，數字與本頁不能直接比較。

## 2. 分組方案

同一個問題用四種方式定義「地區」，流程與推論規則完全相同。它們是並列的分析，不是錯誤或備案。

| 方案 | 代號 | 組別（研究數） | 優點 | 限制 |
|---|---|---|---|---|
| A 洲別 | `continent` | 亞洲 33、歐洲 15、美洲 15、大洋洲 7、非洲 1 | 直接對應研究問題與各國的冷氣政策 | 洲內混合不同氣候；非洲只有 1 篇；歐洲的冷氣建築只有 3 篇 |
| B 緯度帶 × 地形 | `latitude_terrain` | 溫帶：丘陵 15、山地 22、平原 31；熱帶：丘陵 7、山地 8、平原 15 | 依地理條件而非國家分組，地點經逐棟查核 | 20,019 筆只標地區名，無法判定地形；地形如何影響室內熱感受需要說明 |
| B′ 緯度帶 | `latitude` | 溫帶 55、熱帶 22 | 每組研究數最多 | 只是粗略的氣候代理，例如巴基斯坦等炎熱地點歸為溫帶 |
| C Köppen 氣候主類 | `climate` | C 溫帶 44、A 熱帶 19、B 乾燥 10、D 冷溫帶 9 | 氣候依據最直接，可對照 ASHRAE 55 適應性模型 | 由氣候標籤對照（[`koppen_lookup.csv`](../data/koppen_lookup.csv)），未以 Köppen 圖層逐點核對 |

研究數為全部樣本。RQ3、RQ4 需要控制變數齊全，分空調模式後研究數更少。

## 3. 共同規則與讀表方式

| 項目 | 規則 |
|---|---|
| 樣本 | ASHRAE DB II v2.1.0，通過品質檢核、TSV 有效、有室內溫度：105,417 筆、70 個研究、27 國。RQ3、RQ4 用控制變數齊全的 103,807 筆 |
| 操作溫度 | 原始值 41,966 筆。其餘依序用 (ta + tr)/2 補 28,836 筆、黑球溫度 2,058 筆、空氣溫度 32,557 筆；與原始值的差見 [methodology 4.6](../docs/methodology.md#46-資料篩選與缺值) |
| 缺地點欄位 | 只在需要該欄位的方案排除。13 筆無城市的馬來西亞紀錄由國家補洲別與緯度帶 |
| 中國資料 | ASHRAE 的 6,243 筆保留。它與 Chinese dataset 部分重疊，所以兩庫不合併，同溫對照時 ASHRAE 一側排除中國 |
| 信賴區間 | 以研究為單位、依組分層重抽，B = 2,000，seed 20261203。任一組少於 4 篇研究時不報 |
| 判讀 | CI 對照實務門檻：偏暖機率差 5 個百分點、TSV 差 0.25、斜率差 0.05 /°C、溫度差 1 °C，見 [methodology 4.4](../docs/methodology.md#44-實務門檻與判讀)。Holm 校正的 p 值只作輔助 |

分組定義在 [`schemes.py`](../scripts/lib/schemes.py)，推論函式在 [`stats_utils.py`](../scripts/lib/stats_utils.py)，修正過程見 [12/8 審查紀錄](../docs/review_2026-12-08.md)。

**讀表方式**

- 機率差的單位為百分點，方括號為以研究為單位的 95% CI。差值為「第一組 − 參考組」，負值表示第一組較少回報偏暖（評分 ≥ +1）。
- **粗體**為「實務上重要」：整個 CI 超過門檻。
- CI 包含 0 代表資料不足以判斷，不代表沒有差異。「未報」表示有一組少於 4 篇研究，點估計只作線索。
- 分析於 2026-12-08 執行，數字取自 `tables/`；重跑後以 csv 為準。

## 4. 結果

每節先列完整數字，再列圖。每張圖下方固定是**分析的問題、統計方法、結果解讀**與來源。圖 1 為樣本組成，圖 2–8 為 RQ1，9–10 為 RQ2，11–13 為 RQ3，14–17 為 RQ4，18–20 為穩健性，21–22 為溫度偏好，23–25 為對照與探索。

### 4.1 RQ1：熱感受與舒適溫度的分布

**樣本、室溫與熱感受**

| 方案 | 組別 | 紀錄 | 建築 | 研究 | 室溫中位數 [四分位距] | 24–27 °C 偏暖 | 24–27 °C ≥ +2 | 舒適溫度中位數 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| A | 亞洲 | 38,560 | 444 | 33 | 26.2 [23.6, 29.2] | 21.1% | 6.7% | 26.6 |
| A | 歐洲 | 33,278 | 125 | 15 | 23.4 [22.2, 25.0] | 53.1% | 25.8% | 23.5 |
| A | 美洲 | 20,474 | 88 | 15 | 23.7 [22.7, 25.6] | 30.8% | 7.9% | 23.2 |
| A | 大洋洲 | 11,524 | 116 | 7 | 23.9 [22.7, 25.9] | 34.0% | 9.6% | 24.0 |
| A | 非洲 | 1,581 | 29 | 1 | 22.7 [18.5, 26.9] | 47.5% | 13.4% | 23.7 |
| B | 溫帶丘陵 | 10,025 | 101 | 15 | 23.7 [22.3, 25.6] | 40.5% | 13.5% | 23.2 |
| B | 熱帶丘陵 | 7,222 | 82 | 7 | 26.4 [25.2, 28.5] | 17.9% | 5.0% | 26.5 |
| B | 溫帶山地 | 21,723 | 186 | 22 | 24.1 [22.4, 27.2] | 32.2% | 7.7% | 24.0 |
| B | 熱帶山地 | 8,587 | 38 | 8 | 26.9 [23.7, 29.1] | 21.2% | 6.8% | 27.0 |
| B | 溫帶平原 | 24,746 | 156 | 31 | 23.6 [22.0, 26.0] | 35.4% | 12.1% | 23.8 |
| B | 熱帶平原 | 13,095 | 216 | 15 | 26.4 [24.2, 29.2] | 22.4% | 7.6% | 25.8 |
| B′ | 溫帶 | 76,473 | 464 | 55 | 23.5 [22.2, 25.6] | 41.3% | 16.2% | 23.5 |
| B′ | 熱帶 | 28,944 | 338 | 22 | 26.5 [24.5, 29.0] | 20.6% | 6.5% | 26.5 |
| C | C 溫帶 | 61,186 | 338 | 44 | 23.5 [22.3, 25.4] | 42.7% | 17.4% | 23.5 |
| C | A 熱帶 | 21,430 | 251 | 19 | 26.3 [24.4, 28.7] | 20.9% | 6.4% | 26.3 |
| C | B 乾燥 | 16,269 | 170 | 10 | 26.2 [22.9, 29.8] | 22.5% | 6.5% | 25.0 |
| C | D 冷溫帶 | 6,532 | 43 | 9 | 23.1 [22.0, 24.6] | 38.2% | 12.7% | 23.2 |

舒適溫度為 Griffiths 法（G = 0.5），每棟至少 20 筆。非洲只有 1 篇研究，數字只代表突尼西亞。

**建築舒適溫度的組間差**

| 方案 | 比較 | KS 的 D | 平均差，以研究為單位（°C） | 平均差，以建築為單位（°C） | 研究數 |
|---|---|---:|---:|---:|---|
| A | 歐洲 − 亞洲 | 0.40 | −2.7 [−4.5, −0.9] | −2.0 [−2.7, −1.3] | 15/33 |
| A | 美洲 − 亞洲 | 0.57 | −1.9 [−3.3, −0.6] | −2.3 [−3.0, −1.7] | 15/33 |
| A | 大洋洲 − 亞洲 | 0.52 | −2.0 [−3.6, −0.5] | −2.2 [−2.8, −1.6] | 7/33 |
| A | 非洲 − 亞洲 | 0.65 | −3.7（未報） | −4.2 [−5.8, −2.6] | 1/33 |
| B | 熱帶丘陵 − 溫帶丘陵 | 0.72 | +3.3 [+1.1, +5.5] | +3.3 [+2.3, +4.3] | 6/14 |
| B | 熱帶山地 − 溫帶山地 | 0.50 | +3.0 [+1.4, +4.7] | +2.4 [+1.6, +3.3] | 8/22 |
| B | 熱帶平原 − 溫帶平原 | 0.47 | +3.4 [+1.8, +4.9] | +2.6 [+1.8, +3.3] | 13/30 |
| B′ | 熱帶 − 溫帶 | 0.52 | +3.3 [+2.2, +4.3] | +2.8 [+2.3, +3.3] | 22/55 |
| C | A 熱帶 − C 溫帶 | 0.54 | +3.1 [+1.8, +4.3] | +2.6 [+2.1, +3.1] | 19/44 |
| C | B 乾燥 − C 溫帶 | 0.25 | +2.7 [+0.8, +4.7] | +0.9 [+0.0, +1.8] | 10/44 |
| C | D 冷溫帶 − C 溫帶 | 0.22 | −0.4 [−1.8, +0.9] | −0.5 [−1.0, +0.1] | 9/44 |

以建築為單位的區間把同研究的建築當成獨立樣本，會偏窄，結論以研究為準。研究數為「第一組/參考組」。

#### 圖 1　各組的空調模式與季節組成

![四種分組方案各組的空調模式與季節比例，冷氣建築的占比從 B 乾燥 13% 到 D 冷溫帶 61%](figures/readme/01_composition.png)

- **分析的問題**：各組的空調模式與季節比例一樣嗎？如果不一樣，直接比較各組會混進什麼？
- **統計方法**：敘述統計。各組紀錄的列百分比交叉表，不做檢定。
- **結果解讀**：各組組成差很多：冷氣建築占大洋洲 52.2%、亞洲 21.0%，占 D 冷溫帶 60.9%、B 乾燥 12.7%。所以 RQ3 要控制空調模式與季節。
- **來源**：[`01`](../notebooks/01_rq1_distributions.ipynb) 第 1.1 節 → `rq1_composition.csv`

#### 圖 2　室溫與建築舒適溫度

![四種方案各組的室溫與建築舒適溫度盒鬚圖，兩者的中位數幾乎相同](figures/readme/02_temperature_boxes.png)

- **分析的問題**：受訪當下的室溫，在各組本來就一樣嗎？建築的舒適溫度呢？
- **統計方法**：敘述統計（中位數、四分位距、盒鬚圖）。舒適溫度用 Griffiths 法：個人舒適溫度 = 室溫 − 評分 ÷ G，同棟取平均，每棟至少 20 筆、一棟一票。主要用 G = 0.5，另以 0.33 與 0.25 檢查敏感度。
- **結果解讀**：室溫中位數熱帶 26.5 °C、溫帶 23.5 °C，亞洲 26.2 °C、其他洲 22.7 至 23.9 °C。舒適溫度的中位數與室溫幾乎相同，不能直接當成偏好。
- **來源**：[`01`](../notebooks/01_rq1_distributions.ipynb) 第 1.1、1.3 節 → `rq1_summary.csv`、`rq1_building_comfort.csv`；原始圖：室溫 [A](../reports/figures/continent/01_RQ1_operative_temperature.png) [B](../reports/figures/latitude_terrain/01_RQ1_operative_temperature.png) [B′](../reports/figures/latitude/01_RQ1_operative_temperature.png) [C](../reports/figures/climate/01_RQ1_operative_temperature.png)；舒適溫度 [A](../reports/figures/continent/01_RQ1_building_comfort_temperature.png) [B](../reports/figures/latitude_terrain/01_RQ1_building_comfort_temperature.png) [B′](../reports/figures/latitude/01_RQ1_building_comfort_temperature.png) [C](../reports/figures/climate/01_RQ1_building_comfort_temperature.png)

#### 圖 3　室溫相近時的七級熱感受：熱帶與溫帶

![24 至未滿 27 °C 的七級熱感受分布，溫帶 41.3% 回答偏暖，熱帶 20.6%](figures/readme/03_tsv_distribution.png)

- **分析的問題**：室溫都在 24 至未滿 27 °C 時，熱帶與溫帶的回答分布一樣嗎？
- **統計方法**：敘述統計（條件分布）。先限制室溫區間，再算各級的比例。偏暖比例與平均用原始評分計算；畫圖時，小數評分歸到最近的一級。
- **結果解讀**：偏暖比例溫帶 41.3%、熱帶 20.6%；評分 ≥ +2 為 16.2% 對 6.5%。圖中小數評分歸到最近一級，合計會略高。
- **來源**：[`01`](../notebooks/01_rq1_distributions.ipynb) 第 1.2 節 → `rq1_tsv_24_27.csv`、`rq1_tsv_shares_24_27.csv`；原始圖：[A](../reports/figures/continent/01_RQ1_thermal_sensation_24_to_27.png) [B](../reports/figures/latitude_terrain/01_RQ1_thermal_sensation_24_to_27.png) [B′](../reports/figures/latitude/01_RQ1_thermal_sensation_24_to_27.png) [C](../reports/figures/climate/01_RQ1_thermal_sensation_24_to_27.png)

#### 圖 4　室溫相近時的七級熱感受：四種方案

![四種方案在 24 至未滿 27 °C 的七級分布，歐洲偏暖最多，亞洲與熱帶較少](figures/readme/04_tsv_all_schemes.png)

- **分析的問題**：換成洲別、地形或氣候分組，室溫相近時的分布還有差別嗎？
- **統計方法**：與圖 3 相同，四種方案各做一次。
- **結果解讀**：偏暖比例：歐洲 53.1%、亞洲 21.1%；熱帶各地形 17.9% 至 22.4%、溫帶各地形 32.2% 至 40.5%；A 熱帶 20.9%、C 溫帶 42.7%。
- **來源**：[`01`](../notebooks/01_rq1_distributions.ipynb) 第 1.2 節 → `rq1_tsv_24_27.csv`、`rq1_tsv_shares_24_27.csv`；原始圖：[A](../reports/figures/continent/01_RQ1_thermal_sensation_24_to_27.png) [B](../reports/figures/latitude_terrain/01_RQ1_thermal_sensation_24_to_27.png) [B′](../reports/figures/latitude/01_RQ1_thermal_sensation_24_to_27.png) [C](../reports/figures/climate/01_RQ1_thermal_sensation_24_to_27.png)

#### 圖 5　建築舒適溫度的累積分布：熱帶與溫帶

![建築舒適溫度的累積分布，中位數溫帶 23.5 °C、熱帶 26.5 °C](figures/readme/05_comfort_ecdf.png)

- **分析的問題**：兩組建築的舒適溫度，是整個分布都不同，還是只有平均不同？
- **統計方法**：ECDF 呈現整個分布；雙樣本 KS 檢定的 D 是兩條曲線的最大垂直差距；Welch t 比較平均。檢定分別以建築與研究為單位，結論以研究為準。
- **結果解讀**：KS 的 D = 0.52。以研究為單位，熱帶平均高 3.3 °C [2.2, 4.3]；以建築為單位 2.8 °C [2.3, 3.3]，區間偏窄。
- **來源**：[`07`](../notebooks/07_course_methods.ipynb) 第 7.1 節 → `course_two_sample.csv`；原始圖：[A](../reports/figures/continent/07_ecdf_comfort.png) [B](../reports/figures/latitude_terrain/07_ecdf_comfort.png) [B′](../reports/figures/latitude/07_ecdf_comfort.png) [C](../reports/figures/climate/07_ecdf_comfort.png)

#### 圖 6　建築舒適溫度的累積分布：四種方案

![四種方案的建築舒適溫度累積分布，亞洲與熱帶的曲線偏右](figures/readme/06_ecdf_all_schemes.png)

- **分析的問題**：其他分組方式下，舒適溫度的分布也不同嗎？
- **統計方法**：與圖 5 相同，四種方案各做一次。下列差距都以研究為單位。
- **結果解讀**：歐洲比亞洲低 2.7 °C [0.9, 4.5]；熱帶各地形比溫帶高 3.0 至 3.4 °C；D 冷溫帶與 C 溫帶看不出差別。完整數字見上表。
- **來源**：[`07`](../notebooks/07_course_methods.ipynb) 第 7.1 節 → `course_two_sample.csv`；原始圖：[A](../reports/figures/continent/07_ecdf_comfort.png) [B](../reports/figures/latitude_terrain/07_ecdf_comfort.png) [B′](../reports/figures/latitude/07_ecdf_comfort.png) [C](../reports/figures/climate/07_ecdf_comfort.png)

#### 圖 7　舒適溫度適合哪一種分布

![各組建築舒適溫度的 QQ 圖，每格標示 AIC 最低的分布](figures/readme/07_qq_fit.png)

- **分析的問題**：建築舒適溫度可以用常態、對數常態或 Gamma 分布描述嗎？
- **統計方法**：最大概似估計（MLE）配適三種分布，以 AIC 選出相對最好的一種，再用 QQ 圖與 KS 適合度檢查。只做至少 20 棟建築的組。
- **結果解讀**：15 組中，AIC 最低的是常態 6 組、對數常態 6 組、Gamma 3 組，多數相差不到 4。組間比較因此不依賴分布假設。
- **來源**：[`07`](../notebooks/07_course_methods.ipynb) 第 7.2 節 → `course_mle_fit.csv`；原始圖：[A](../reports/figures/continent/07_qq_comfort.png) [B](../reports/figures/latitude_terrain/07_qq_comfort.png) [B′](../reports/figures/latitude/07_qq_comfort.png) [C](../reports/figures/climate/07_qq_comfort.png)

#### 圖 8　舒適溫度與緯度、室外溫度的相關

![建築舒適溫度對緯度與室外滑動平均溫度的散布圖，深色點為研究平均](figures/readme/08_correlations.png)

- **分析的問題**：舒適溫度和所在地的緯度、室外溫度有關嗎？
- **統計方法**：Pearson 相關，95% CI 用 Fisher z 轉換，以研究平均為單位；另以 Spearman 與 Kendall 等級相關核對。
- **結果解讀**：研究層級：與緯度 r = −0.60 [−0.73, −0.42]，與室外溫度 r = +0.62 [+0.41, +0.77]。部分相關來自舒適溫度貼近室溫，不全是適應。
- **來源**：[`07`](../notebooks/07_course_methods.ipynb) 第 7.4 節 → [`course_correlations.csv`](../reports/tables/common/course_correlations.csv)；原始圖：[全部建築](../reports/figures/common/07_comfort_correlations.png)

### 4.2 RQ2：室溫相同時的偏暖機率

各方案標準化後的差距，與 RQ3 並列在 [4.3 的表](#43-rq3控制其他因子後的地區差)。

#### 圖 9　偏暖比例與室溫標準化：熱帶與溫帶

![左為 24、26、28 °C 的實際偏暖比例，右為室溫標準化後溫帶 37.8%、熱帶 19.4%](figures/readme/09_warm_share.png)

- **分析的問題**：把兩組的室溫分布調成一樣後，偏暖比例還有差嗎？
- **統計方法**：左圖是條件機率 P(偏暖 | 室溫 ±0.5 °C)。右圖用全機率定理做直接標準化：把 22–30 °C 分成四段，兩組都乘上同一組權重。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次），另以 Dirichlet Bootstrap 與逐一剔除研究核對。
- **結果解讀**：標準化後溫帶 37.8%、熱帶 19.4%，差 −18.3 [−24.5, −10.5]；Dirichlet [−24.8, −11.6]；逐一剔除研究 −19.3 至 −14.1。
- **來源**：[`02`](../notebooks/02_rq2_warm_probability.ipynb) 第 2.2 節 → `rq2_observed.csv`、`rq2_standardized.csv`、`rq2_contrasts.csv`；原始圖：[A](../reports/figures/continent/02_RQ2_warm_probability.png) [B](../reports/figures/latitude_terrain/02_RQ2_warm_probability.png) [B′](../reports/figures/latitude/02_RQ2_warm_probability.png) [C](../reports/figures/climate/02_RQ2_warm_probability.png)

#### 圖 10　偏暖比例與室溫標準化：四種方案

![四種方案各組在三個溫度的偏暖比例，以及室溫標準化後的比例](figures/readme/10_warm_share_all_schemes.png)

- **分析的問題**：換一種分組，室溫一致後差距還在嗎？
- **統計方法**：與圖 9 相同，四種方案各做一次；同一方案內各組使用相同權重。任一組少於 4 篇研究時不報 CI。
- **結果解讀**：可報 CI 的 10 個比較中，8 個整段超過 5 個百分點。例外是熱帶平原 − 溫帶平原（不為 0，是否達門檻未定）與 D 冷溫帶 − C 溫帶（無法判斷）。
- **來源**：[`02`](../notebooks/02_rq2_warm_probability.ipynb) 第 2.2 節 → `rq2_observed.csv`、`rq2_standardized.csv`、`rq2_contrasts.csv`；原始圖：[A](../reports/figures/continent/02_RQ2_warm_probability.png) [B](../reports/figures/latitude_terrain/02_RQ2_warm_probability.png) [B′](../reports/figures/latitude/02_RQ2_warm_probability.png) [C](../reports/figures/climate/02_RQ2_warm_probability.png)

### 4.3 RQ3：控制其他因子後的地區差

| 方案 | 比較 | RQ2 室溫標準化 | RQ3 全部樣本 | RQ3 冷氣建築 | RQ3 自然通風 | RQ3 研究數（依序） |
|---|---|---:|---:|---:|---:|---|
| A | 歐洲 − 亞洲 | **+27.8 [+18.3, +34.8]** | **+31.7 [+20.9, +40.6]** | +36.6（未報） | **+35.5 [+20.0, +47.1]** | 14/30、3/15、12/20 |
| A | 美洲 − 亞洲 | **+11.7 [+5.4, +20.5]** | **+13.0 [+5.4, +23.5]** | **+26.8 [+10.8, +38.6]** | +11.1 [−4.7, +33.0] | 15/30、10/15、5/20 |
| A | 大洋洲 − 亞洲 | **+12.5 [+5.1, +26.0]** | +13.2 [+4.3, +28.0] | +17.7 [+1.9, +30.5] | +10.3（未報） | 7/30、5/15、2/20 |
| A | 非洲 − 亞洲 | +19.4（未報） | +27.3（未報） | — | +25.6（未報） | 1/30、—、1/20 |
| B | 熱帶丘陵 − 溫帶丘陵 | **−20.9 [−31.4, −12.6]** | **−21.8 [−35.3, −13.7]** | −28.0 [−43.6, −4.7] | **−24.1 [−43.0, −5.7]** | 7/14、4/8、5/8 |
| B | 熱帶山地 − 溫帶山地 | **−11.5 [−19.2, −5.3]** | −10.2 [−19.9, −1.7] | −22.0 [−37.8, −4.0] | −10.1 [−24.7, +2.0] | 8/21、4/8、4/13 |
| B | 熱帶平原 − 溫帶平原 | −13.1 [−23.7, −4.5] | −12.3 [−24.6, −1.7] | −11.0 [−22.9, +3.8] | −13.6 [−40.0, +3.2] | 15/28、10/12、7/18 |
| B′ | 熱帶 − 溫帶 | **−18.3 [−24.5, −10.5]** | **−17.6 [−26.0, −9.0]** | **−24.6 [−33.9, −9.8]** | **−19.1 [−30.0, −7.0]** | 22/51、14/24、12/31 |
| C | A 熱帶 − C 溫帶 | **−20.1 [−26.9, −11.7]** | **−21.9 [−29.2, −12.4]** | **−25.7 [−35.0, −5.5]** | **−25.7 [−36.1, −11.7]** | 19/42、14/17、10/28 |
| C | B 乾燥 − C 溫帶 | **−17.5 [−27.8, −7.3]** | **−21.0 [−31.5, −8.3]** | −3.5 [−30.4, +19.7] | **−25.8 [−38.4, −8.3]** | 10/42、4/17、7/28 |
| C | D 冷溫帶 − C 溫帶 | −4.6 [−13.6, +9.9] | −9.5 [−19.8, +6.1] | −4.8 [−14.8, +13.1] | −25.0（未報） | 7/42、5/17、2/28 |

RQ2 只讓各組的室溫分布相同。RQ3 另外控制季節、建築用途與空調模式，並固定在 26 °C。研究數為「第一組/參考組」，依全部、冷氣、自然通風排列。

- **方向一致**：亞洲、熱帶與乾燥氣候的受訪者，在同樣室溫下較少回報偏暖。
- **冷氣建築內也成立**：熱帶 − 溫帶（B′）、A 熱帶 − C 溫帶（C）與美洲 − 亞洲（A）都超過門檻。冷氣政策只管冷氣建築，這一欄與政策最相關。
- **歐洲 − 亞洲要小心使用**：差距最大，但歐洲的冷氣建築只有 3 篇研究，無法推論。

#### 圖 11　26 °C 的調整後偏暖機率差：熱帶 − 溫帶（主結果）

![控制季節、建築用途與空調模式後的偏暖機率差：全部 −17.6、冷氣 −24.6、自然通風 −19.1](figures/readme/11_adjusted_difference.png)

- **分析的問題**：再控制季節、建築用途與空調模式後，同樣 26 °C 的差距還在嗎？冷氣建築裡也一樣嗎？
- **統計方法**：Logistic Regression（MLE），自變數為室溫、季節、建築用途、空調模式與組別。再做模型標準化：把每筆紀錄的室溫都設為 26 °C，分別當成熱帶與溫帶預測一次，平均後相減。冷氣與自然通風另外各自配適。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次）。
- **結果解讀**：全部 −17.6 [−26.0, −9.0]、冷氣 −24.6 [−33.9, −9.8]、自然通風 −19.1 [−30.0, −7.0]，都超過門檻。評分差 −0.53 [−0.70, −0.36]。
- **來源**：[`03`](../notebooks/03_rq3_adjusted.ipynb) 第 3.2 節 → `rq3_contrasts.csv`；原始圖：[A](../reports/figures/continent/03_RQ3_adjusted_warm_probability_at_26C.png) [B](../reports/figures/latitude_terrain/03_RQ3_adjusted_warm_probability_at_26C.png) [B′](../reports/figures/latitude/03_RQ3_adjusted_warm_probability_at_26C.png) [C](../reports/figures/climate/03_RQ3_adjusted_warm_probability_at_26C.png)

#### 圖 12　26 °C 的調整後偏暖機率差：四種方案

![四種分組方案在 26 °C 的調整後偏暖機率差與 95% CI](figures/readme/12_four_schemes.png)

- **分析的問題**：結論會不會只是熱帶與溫帶這種分法造成的？
- **統計方法**：與圖 11 的全部建築相同，四種方案各做一次。任一組少於 4 篇研究時不報 CI。
- **結果解讀**：可報 CI 的 10 個比較中，6 個整段超過門檻、3 個不為 0 但未必達門檻、1 個無法判斷。加入組別後，R² 約增加 0.03。
- **來源**：[`03`](../notebooks/03_rq3_adjusted.ipynb) 第 3.1、3.2 節 → `rq3_contrasts.csv`、`rq3_tests.csv`；原始圖：[A](../reports/figures/continent/03_RQ3_adjusted_warm_probability_at_26C.png) [B](../reports/figures/latitude_terrain/03_RQ3_adjusted_warm_probability_at_26C.png) [B′](../reports/figures/latitude/03_RQ3_adjusted_warm_probability_at_26C.png) [C](../reports/figures/climate/03_RQ3_adjusted_warm_probability_at_26C.png)

#### 圖 13　分空調模式的調整後差距：四種方案

![四種方案分全部、冷氣與自然通風建築的調整後偏暖機率差](figures/readme/13_adjusted_by_cooling.png)

- **分析的問題**：只看冷氣建築，或只看自然通風建築，各方案的差距還在嗎？
- **統計方法**：與圖 11 相同，依空調模式分層，各自配適模型。分層後研究數變少，少於 4 篇不報 CI。
- **結果解讀**：冷氣建築中超過門檻的是美洲 − 亞洲、熱帶 − 溫帶與 A 熱帶 − C 溫帶。歐洲的冷氣建築只有 3 篇研究，不報 CI。
- **來源**：[`03`](../notebooks/03_rq3_adjusted.ipynb) 第 3.2 節 → `rq3_contrasts.csv`；原始圖：[A](../reports/figures/continent/03_RQ3_adjusted_warm_probability_at_26C.png) [B](../reports/figures/latitude_terrain/03_RQ3_adjusted_warm_probability_at_26C.png) [B′](../reports/figures/latitude/03_RQ3_adjusted_warm_probability_at_26C.png) [C](../reports/figures/climate/03_RQ3_adjusted_warm_probability_at_26C.png)

### 4.4 RQ4：溫度敏感度與中性溫度

**斜率差**（每升高 1 °C 的評分增加量之差，門檻 0.05）

| 方案 | 比較 | 全部建築 | 只用自然通風 |
|---|---|---:|---:|
| A | 歐洲 − 亞洲 | +0.003 [−0.080, +0.105] | −0.004 [−0.071, +0.110] |
| A | 美洲 − 亞洲 | −0.003 [−0.043, +0.056] | −0.015 [−0.044, +0.129] |
| A | 大洋洲 − 亞洲 | +0.004 [−0.058, +0.098] | +0.060（未報） |
| A | 非洲 − 亞洲 | +0.020（未報） | +0.021（未報） |
| B | 熱帶丘陵 − 溫帶丘陵 | +0.078 [−0.000, +0.135] | +0.080 [−0.000, +0.171] |
| B | 熱帶山地 − 溫帶山地 | +0.079 [+0.040, +0.133] | +0.072 [−0.053, +0.181] |
| B | 熱帶平原 − 溫帶平原 | +0.067 [+0.025, +0.099] | **+0.114 [+0.050, +0.231]** |
| B′ | 熱帶 − 溫帶 | +0.065 [+0.031, +0.096] | +0.074 [+0.030, +0.121] |
| C | A 熱帶 − C 溫帶 | +0.048 [−0.004, +0.098] | +0.068 [−0.003, +0.140] |
| C | B 乾燥 − C 溫帶 | −0.009 [−0.073, +0.029] | +0.002 [−0.071, +0.039] |
| C | D 冷溫帶 − C 溫帶 | −0.042 [−0.109, +0.143] | −0.078（未報） |

- 熱帶的斜率大於溫帶（B′），但是否達門檻未定。方案 A、C 的資料不足以分辨差異是整體平移，還是敏感度不同。

**中性溫度**（平均評分為 0 的室溫，°C）

| 方案 | 組別 | 冷氣 | 混合 | 自然通風 |
|---|---|---:|---:|---:|
| A | 亞洲 | 25.9 [25.1, 26.8] | 26.4 [25.1, 27.3] | 25.2 [24.1, 26.1] |
| A | 歐洲 | 未估計 | 22.3 [16.2, 23.9] | 20.3 [16.0, 21.7] |
| A | 美洲 | 未估計 | 24.1（未報） | 23.1 [22.5, 24.7] |
| A | 大洋洲 | 未估計 | 21.9（未報） | 24.9（未報） |
| A | 非洲 | 未估計 | — | 未估計 |
| B | 溫帶丘陵 | 未估計 | 22.1 [20.0, 22.8] | 20.5 [18.5, 22.1] |
| B | 熱帶丘陵 | 未估計 | 26.7（未報） | 26.0 [25.4, 28.5] |
| B | 溫帶山地 | 未估計 | 23.6 [22.2, 24.4] | 23.5 [22.3, 24.4] |
| B | 熱帶山地 | 27.3 [26.3, 30.0] | 25.5（未報） | 26.7 [24.7, 28.8] |
| B | 溫帶平原 | 24.2 [23.1, 25.7] | 24.2 [23.2, 25.6] | 21.8 [19.7, 24.6] |
| B | 熱帶平原 | 25.3 [24.6, 26.1] | 27.3 [26.6, 29.3] | 27.8 [27.1, 28.6] |
| B′ | 溫帶 | 未估計 | 23.3 [22.3, 23.9] | 21.9 [20.6, 23.5] |
| B′ | 熱帶 | 25.8 [25.1, 26.6] | 26.8 [25.9, 28.1] | 26.7 [25.9, 27.8] |
| C | C 溫帶 | 未估計 | 23.6 [22.4, 24.3] | 21.1 [19.7, 22.6] |
| C | A 熱帶 | 25.8 [25.0, 26.6] | 27.1 [26.3, 29.8] | 26.6 [25.7, 28.1] |
| C | B 乾燥 | 未估計 | 26.8 [26.5, 28.0] | 25.0 [22.7, 26.5] |
| C | D 冷溫帶 | 未估計 | 未估計 | 22.8（未報） |

「未估計」表示少於 500 筆、室溫四分位距小於 2 °C、只有 1 篇研究，或斜率 CI 下界不超過 0.05；各格原因見 `rq4_neutral_temperature.csv` 的 `status` 欄。「未報」為 2 至 3 篇研究，只有點估計。

#### 圖 14　溫度敏感度的差距：熱帶 − 溫帶

![每升高 1 °C 的評分增加量差：全部 +0.065，自然通風 +0.074](figures/readme/14_slope_difference.png)

- **分析的問題**：熱帶組較少覺得暖，是因為對溫度變化比較不敏感嗎？
- **統計方法**：多元線性迴歸，加入「室溫 × 組別」交互作用，其係數就是兩組的斜率差；同時控制季節、建築用途與空調模式（空調模式也可改變斜率）。另做只用自然通風建築的版本。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次），門檻為每度 0.05 分。
- **結果解讀**：全部建築 +0.065 [+0.031, +0.096]，自然通風 +0.074 [+0.030, +0.121]。不為 0，是否達 0.05 的門檻未定。
- **來源**：[`04`](../notebooks/04_rq4_sensitivity.ipynb) 第 4.1 節 → `rq4_slope_differences.csv`、`rq4_group_slopes_nv.csv`；原始圖：[A](../reports/figures/continent/04_RQ4_slope_differences.png) [B](../reports/figures/latitude_terrain/04_RQ4_slope_differences.png) [B′](../reports/figures/latitude/04_RQ4_slope_differences.png) [C](../reports/figures/climate/04_RQ4_slope_differences.png)

#### 圖 15　溫度敏感度的差距：四種方案

![四種方案的斜率差，緯度分組多為正值，洲別與氣候分組的區間包含 0](figures/readme/15_slopes_all_schemes.png)

- **分析的問題**：其他分組方式，也看得出敏感度不同嗎？
- **統計方法**：與圖 14 相同，四種方案各做一次。
- **結果解讀**：緯度分組的山地與平原不為 0；只有自然通風的平原整段超過門檻（+0.114 [+0.050, +0.231]）。洲別與氣候分組都無法判斷。
- **來源**：[`04`](../notebooks/04_rq4_sensitivity.ipynb) 第 4.1 節 → `rq4_slope_differences.csv`；原始圖：[A](../reports/figures/continent/04_RQ4_slope_differences.png) [B](../reports/figures/latitude_terrain/04_RQ4_slope_differences.png) [B′](../reports/figures/latitude/04_RQ4_slope_differences.png) [C](../reports/figures/climate/04_RQ4_slope_differences.png)

#### 圖 16　自然通風建築的簡單線性迴歸

![四種方案各組的評分對室溫迴歸線，熱帶的線較陡](figures/readme/16_nv_regression.png)

- **分析的問題**：只用室溫，能把評分預測到什麼程度？
- **統計方法**：簡單線性迴歸（最小平方法），只用自然通風建築。計算平均反應的信賴區間與個人回答的預測區間。公式假設每筆紀錄獨立，所以算出的區間偏窄，斜率的不確定性以研究層級 Bootstrap 為準。
- **結果解讀**：斜率熱帶 0.195、溫帶 0.130，R² 為 0.20 與 0.19。26 °C 的個人預測區間橫跨四級以上，模型不能預測個人。
- **來源**：[`07`](../notebooks/07_course_methods.ipynb) 第 7.3 節 → `course_regression_nv.csv`；原始圖：[A](../reports/figures/continent/07_regression_nv.png) [B](../reports/figures/latitude_terrain/07_regression_nv.png) [B′](../reports/figures/latitude/07_regression_nv.png) [C](../reports/figures/climate/07_regression_nv.png)

#### 圖 17　熱中性溫度

![各組在冷氣、混合與自然通風建築的中性溫度，冷氣建築多數無法估計](figures/readme/17_neutral_temperature.png)

- **分析的問題**：平均評分剛好為 0（不冷不熱）的室溫，各組差幾度？
- **統計方法**：每個「組別 × 空調模式」各做一條簡單線性迴歸，中性溫度 = −截距 ÷ 斜率。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次）。少於 500 筆、室溫四分位距小於 2 °C、只有 1 篇研究，或斜率 CI 下界不超過 0.05 時不估計。
- **結果解讀**：自然通風：熱帶 26.7 °C [25.9, 27.8]、溫帶 21.9 °C [20.6, 23.5]。溫帶與歐洲的冷氣建築室溫太集中，無法估計。
- **來源**：[`04`](../notebooks/04_rq4_sensitivity.ipynb) 第 4.2 節 → `rq4_neutral_temperature.csv`；原始圖：[A](../reports/figures/continent/04_RQ4_neutral_temperature.png) [B](../reports/figures/latitude_terrain/04_RQ4_neutral_temperature.png) [B′](../reports/figures/latitude/04_RQ4_neutral_temperature.png) [C](../reports/figures/climate/04_RQ4_neutral_temperature.png)

### 4.5 穩健性

沿用 RQ3 全部樣本的做法，更換模型、樣本或結果變數：

| 方案 | 比較 | 主分析 | 混合模型 | 僅原始操作溫度 | TSV ≥ +2 | 想更涼 |
|---|---|---:|---:|---:|---:|---:|
| A | 歐洲 − 亞洲 | **+31.7 [+20.9, +40.6]** | **+26.1 [+17.6, +34.5]** | **+33.4 [+6.7, +63.3]** | +17.6 [+3.3, +30.4] | +15.2 [−3.8, +27.1] |
| A | 美洲 − 亞洲 | **+13.0 [+5.4, +23.5]** | +10.3 [+2.0, +18.6] | +16.1 [−0.3, +35.2] | +1.8 [−2.5, +9.2] | +4.6 [−7.3, +18.0] |
| A | 大洋洲 − 亞洲 | +13.2 [+4.3, +28.0] | +14.4 [+3.5, +25.3] | +11.5 [+1.7, +29.6] | +4.0 [+0.4, +12.4] | +10.3 [+0.6, +18.8] |
| B | 熱帶丘陵 − 溫帶丘陵 | **−21.8 [−35.3, −13.7]** | **−26.0 [−40.3, −11.7]** | −40.7（未報） | −8.1 [−20.2, −1.6] | −4.3 [−18.4, +7.8] |
| B | 熱帶山地 − 溫帶山地 | −10.2 [−19.9, −1.7] | −15.9 [−28.6, −3.2] | −19.6（未報） | +2.1 [−4.0, +7.2] | +5.6 [−11.3, +15.3] |
| B | 熱帶平原 − 溫帶平原 | −12.3 [−24.6, −1.7] | −14.5 [−24.5, −4.6] | −5.3 [−27.6, +9.5] | −3.8 [−12.7, +1.8] | −0.6 [−12.6, +11.0] |
| B′ | 熱帶 − 溫帶 | **−17.6 [−26.0, −9.0]** | **−15.3 [−22.6, −7.9]** | **−19.6 [−32.3, −7.7]** | −5.8 [−13.3, +0.2] | −3.9 [−13.4, +5.9] |
| C | A 熱帶 − C 溫帶 | **−21.9 [−29.2, −12.4]** | **−15.0 [−23.5, −6.6]** | **−26.0 [−36.0, −14.0]** | −10.0 [−18.2, −1.5] | −5.8 [−16.2, +6.0] |
| C | B 乾燥 − C 溫帶 | **−21.0 [−31.5, −8.3]** | −15.2 [−25.9, −4.4] | −19.5 [−35.9, +5.7] | −10.3 [−18.6, −1.8] | −7.4 [−21.0, +6.4] |
| C | D 冷溫帶 − C 溫帶 | −9.5 [−19.8, +6.1] | −0.2 [−12.7, +12.3] | −7.0（未報） | −9.3 [−17.8, +4.7] | −11.1（未報） |

- **混合模型**：以「研究 × 組別」為隨機截距。主分析的 6 項重要比較方向都相同，CI 也都不含 0。
- **僅原始操作溫度**：不使用補齊的溫度。方向都相同，但模型樣本的研究數從 66 降到 31，CI 較寬。方案 B 丘陵差距最大，此時熱帶丘陵只有 3 篇研究。
- **想更涼**：主分析的 6 項重要比較，CI 全部包含 0。全部比較中只有大洋洲 − 亞洲不含 0，但是否達門檻未定，Holm 校正後 p = 0.12。在同一批有熱偏好的樣本中改回 TSV ≥ +1，6 項仍全部達門檻，所以差別主要來自結果變數，不是樣本。量表語意不同的解釋因此還不能排除。

#### 圖 18　換模型、換樣本：熱帶 − 溫帶

![三種做法的偏暖機率差：主分析 −17.6、混合效果模型 −15.3、只用原始操作溫度 −19.6](figures/readme/18_robustness.png)

- **分析的問題**：主結果會不會是某一種模型、補齊的溫度，或某一篇研究造成的？
- **統計方法**：三種檢查：(1) 線性機率混合模型，以「研究 × 組別」為隨機截距，CI 用 Wald 法；(2) 只留原始欄位就有操作溫度的紀錄，重做主分析；(3) 逐一剔除研究。
- **結果解讀**：混合模型 −15.3 [−22.6, −7.9]、只用原始操作溫度 −19.6 [−32.3, −7.7]，都整段超過門檻。
- **來源**：[`06`](../notebooks/06_robustness.ipynb) 第 6.1、6.2 節 → `sens_outcomes.csv`、`mixed_models.csv`、`rq3_contrasts.csv`；原始圖：[A](../reports/figures/continent/06_mixed_vs_bootstrap.png) [B](../reports/figures/latitude_terrain/06_mixed_vs_bootstrap.png) [B′](../reports/figures/latitude/06_mixed_vs_bootstrap.png) [C](../reports/figures/climate/06_mixed_vs_bootstrap.png)

#### 圖 19　混合效果模型與主分析對照：四種方案

![四種方案的評分差、偏暖機率差與斜率差，主分析與混合模型並列](figures/readme/19_mixed_vs_bootstrap.png)

- **分析的問題**：其他方案改用混合效果模型，結論也不變嗎？
- **統計方法**：線性混合模型（REML）估計評分差，線性機率混合模型估計偏暖機率差，兩者以「研究 × 組別」為隨機截距；斜率差另加隨機斜率。邏輯斯混合模型因變分近似會低估不確定性，只核對點估計。
- **結果解讀**：偏暖機率差的 11 個比較方向都相同，只有 D 冷溫帶 − C 溫帶的 CI 包含 0。斜率差有 4 個比較方向改變。
- **來源**：[`06`](../notebooks/06_robustness.ipynb) 第 6.2、6.3 節 → `mixed_models.csv`；原始圖：[A](../reports/figures/continent/06_mixed_vs_bootstrap.png) [B](../reports/figures/latitude_terrain/06_mixed_vs_bootstrap.png) [B′](../reports/figures/latitude/06_mixed_vs_bootstrap.png) [C](../reports/figures/climate/06_mixed_vs_bootstrap.png)

#### 圖 20　換樣本、換結果變數：四種方案

![四種方案在五種設定下的調整後差距，換成想更涼後多數區間包含 0](figures/readme/20_sensitivity_outcomes.png)

- **分析的問題**：只用原始溫度、把「偏暖」改得更嚴格，或改問「想更涼」，結論還成立嗎？
- **統計方法**：與圖 11 的全部建築相同，每次只換一項：樣本（原始操作溫度、有填溫度偏好者），或結果變數（評分 ≥ +2、想更涼）。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次）。
- **結果解讀**：原始操作溫度：方向都相同。≥ +2：沒有比較整段超過門檻。想更涼：只有大洋洲 − 亞洲不含 0（Holm p = 0.12）。
- **來源**：[`06`](../notebooks/06_robustness.ipynb) 第 6.1 節 → `sens_outcomes.csv`；原始圖：[A](../reports/figures/continent/06_sensitivity_outcomes.png) [B](../reports/figures/latitude_terrain/06_sensitivity_outcomes.png) [B′](../reports/figures/latitude/06_sensitivity_outcomes.png) [C](../reports/figures/climate/06_sensitivity_outcomes.png)

### 4.6 覺得偏暖，等於想降溫嗎？

**26 °C 附近（25.5 至 26.5 °C）各級熱感受的溫度偏好**

| 熱感受 | 全部：想更涼 | 全部：維持原狀 | 熱帶：想更涼 | 溫帶：想更涼 | 筆數（全部） |
|---|---:|---:|---:|---:|---:|
| 偏冷或中性（TSV < +1） | 17.2% [11.9, 22.7] | 69.6% | 21.5% [14.5, 27.5] | 11.4% [7.9, 17.1] | 4,947 |
| 稍暖（+1） | 75.4% [71.3, 78.8] | 21.8% | 72.3% [68.0, 79.5] | 77.0% [71.7, 79.8] | 1,626 |
| 暖（+2） | 87.3% [79.1, 91.3] | 9.5% | 79.7% [73.0, 91.1] | 89.8% [80.4, 92.5] | 895 |
| 熱（+3） | 94.2% [85.1, 98.9] | 4.1% | 84.8% [81.8, 100.0] | 97.9% [91.7, 100.0] | 342 |

描述統計，沒有控制其他因子。全部室溫的版本見 [preference_by_sensation.csv](tables/common/preference_by_sensation.csv)。

#### 圖 21　「覺得偏暖」與「想更涼」的差距：熱帶 − 溫帶

![同一批受訪者，覺得偏暖的差距 −17.7，想更涼的差距 −3.9](figures/readme/21_warm_vs_cooler.png)

- **分析的問題**：熱帶組較少覺得偏暖，代表他們也較少想降溫嗎？
- **統計方法**：與圖 11 相同的模型與標準化，只用有填溫度偏好的紀錄，並把結果變數從「評分 ≥ +1」換成「想更涼」。兩列用同一批人。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次）。
- **結果解讀**：覺得偏暖 −17.7 [−27.2, −8.7]；想更涼 −3.9 [−13.4, +5.9]，資料不足以判斷。
- **來源**：[`06`](../notebooks/06_robustness.ipynb) 第 6.1 節 → `sens_outcomes.csv`；原始圖：[A](../reports/figures/continent/06_sensitivity_outcomes.png) [B](../reports/figures/latitude_terrain/06_sensitivity_outcomes.png) [B′](../reports/figures/latitude/06_sensitivity_outcomes.png) [C](../reports/figures/climate/06_sensitivity_outcomes.png)

#### 圖 22　各級熱感受的溫度偏好

![26 °C 附近各級感受的溫度偏好：稍暖者 75% 想更涼、22% 維持原狀](figures/readme/22_preference_by_sensation.png)

- **分析的問題**：說自己「稍暖」的人，都想降溫嗎？
- **統計方法**：交叉表與條件比例 P(想更涼 | 熱感受)，取 25.5 至 26.5 °C 有填溫度偏好的紀錄。95% CI 用以研究為單位的群聚 Bootstrap（重抽 2,000 次）。這是描述統計，沒有控制其他因子。
- **結果解讀**：「稍暖」者 75.4% 想更涼 [71.3, 78.8]、21.8% 想維持原狀。沒有說偏暖的人也有 17.2% 想更涼。
- **來源**：[`03_preference_by_sensation.py`](../scripts/03_preference_by_sensation.py) → [`preference_by_sensation.csv`](../reports/tables/common/preference_by_sensation.csv)

### 4.7 對照資料與探索階段

圖 24、25 來自探索階段（ASHRAE 41,846 筆，只取原始操作溫度並排除中國），不能和前面的正式結果直接比較。

#### 圖 23　中國資料的同溫對照

![中國資料與 ASHRAE 其他國家在三個溫度的偏暖比例，以及中國資料依 Class 拆開](figures/readme/23_china.png)

- **分析的問題**：換一批獨立蒐集的中國受訪者，也是較少回答偏暖嗎？
- **統計方法**：敘述統計（條件比例），各溫度 ±0.5 °C。兩庫有部分重複紀錄，所以不合併，ASHRAE 一側排除中國。沒有控制季節與建築。
- **結果解讀**：中國資料 24.4%、21.4%、37.7%，ASHRAE 其他國家 29.5%、36.2%、43.7%。Class I 的型態與其他兩級不同，只作描述。
- **來源**：[`01_china_profile.ipynb`](../data/01_china_profile.ipynb) → [`china_profile.csv`](../data/processed/china_profile.csv)

#### 圖 24　探索階段：哪些因子最重要

![左為各因子的 drop-one ΔR²，中為各溫度區間的偏暖比例，右為七級分布](figures/readme/24_eda_factors.png)

- **分析的問題**：影響熱感受的因子很多，為什麼聚焦在地區與室溫？
- **統計方法**：左圖是多元線性迴歸的 drop-one ΔR²：拿掉一個因子後，R² 下降多少（完整模型 R² = 0.242，31,839 筆）。中、右圖是條件機率與七級分布。
- **結果解讀**：ΔR²：室溫 0.117、地區 0.027、風速 0.011，其餘都在 0.004 以下。
- **來源**：[`02_regional_eda.py`](../scripts/02_regional_eda.py) → [regional_eda.md](../reports/regional_eda.md)；原始圖：[各溫度偏暖比例](../reports/figures/eda_warm_prob_by_temp.png)、[七級分布](../reports/figures/eda_tsv_distribution_24_27.png)

#### 圖 25　探索階段：其他資料、年代與語言

![左為三套資料的偏暖比例，中為各國不同年代的中性溫度，右為各語言把字詞放在量尺上的位置](figures/readme/25_eda_other_data.png)

- **分析的問題**：其他資料、不同年代，或問卷翻譯不同，會不會改變看法？
- **統計方法**：敘述統計。左圖為三套資料在 24 至 27 °C 的偏暖比例；中圖對各國、各年代做簡單線性迴歸，求評分為 0 的室溫；右圖取各語言把「中性、稍暖、暖」放在 0–100 尺上的中位數。
- **結果解讀**：Scales：亞洲 15.2%、歐洲 32.0%、美洲 6.9%（只有 145 筆）。「稍暖」在各語言的位置從 62 到 68，語意差異還不能排除。
- **來源**：[`02_regional_eda.py`](../scripts/02_regional_eda.py) → [regional_eda.md](../reports/regional_eda.md)

## 5. 選擇主體方案

| 最終報告的重點 | 建議方案 |
|---|---|
| 各國或各洲的冷氣政策 | A。需說明歐洲的冷氣建築研究不足 |
| 用地理或氣候解釋差異 | B′ 或 C。熱帶 − 溫帶在冷氣、自然通風、混合模型與僅原始操作溫度下都成立，是最穩健的結果 |
| 檢查結果是否隨地形改變 | B，放附錄 |

- 選擇理由寫研究問題與研究數，不寫「哪個比較顯著」。
- 無論選哪一個，都要一併說明「想更涼」的結果，以及其他方案的結論。

## 6. 如何重跑與產生 Word 報告

在專案根目錄執行 `uv sync --locked`，選 `.venv` 的 Python 作為 Jupyter kernel，依序執行：

| 順序 | Notebook | 產出 |
|---|---|---|
| 1 | [`data/00_clean.ipynb`](../data/00_clean.ipynb) | `data/processed/rq_analysis.csv` |
| 2 | [`01_rq1_distributions.ipynb`](../notebooks/01_rq1_distributions.ipynb) | `rq1_*.csv`、`01_*.png` |
| 3 | [`02_rq2_warm_probability.ipynb`](../notebooks/02_rq2_warm_probability.ipynb) | `rq2_*.csv`、`02_*.png` |
| 4 | [`03_rq3_adjusted.ipynb`](../notebooks/03_rq3_adjusted.ipynb) | `rq3_*.csv`、`03_*.png`（約 15 分鐘） |
| 5 | [`04_rq4_sensitivity.ipynb`](../notebooks/04_rq4_sensitivity.ipynb) | `rq4_*.csv`、`04_*.png` |
| 6 | [`06_robustness.ipynb`](../notebooks/06_robustness.ipynb) | `sens_outcomes.csv`、`mixed_models.csv`、`06_*.png`（約 30 分鐘） |
| 7 | [`07_course_methods.ipynb`](../notebooks/07_course_methods.ipynb) | `course_*.csv`、`07_*.png` |
| 8 | [`05_build_report.ipynb`](../notebooks/05_build_report.ipynb) | Word 報告；讀取前面的結果，所以最後執行 |

**修改 Word 報告**

- 不要手動編輯 docx，改 05 再重跑。05 的推論數字都讀自 `tables/`，不重算。
- 報告結構：摘要與英文摘要、緒論、資料、方法（第 1–3 章），四種方案各一章（第 4–7 章），中國對照、方案比較、穩健性、課程方法、討論、結論、資料處理細節（第 8–14 章），參考文獻與附錄。
- 小結、討論與結論的文字會核對它依據的判讀。重跑後若判讀改變，05 會停止並指出要更新的文字。
- 引用文獻時，把書目加進 05 的 `REFERENCES`，內文用 `cite()`；兩邊不一致會報錯。
- 目錄預設只有章名。在 Word 對目錄按右鍵，選「更新功能變數」，就會帶出頁碼。

**新增分組方案**：在 `schemes.py` 加一個 `Scheme`，把代號加入各 notebook 的 `SCHEME_KEYS`（05 為 `REPORT_SCHEMES`，並補上小結文字 `SUMMARY`），依上表順序重跑，再更新本頁。

**重畫中文圖**：notebooks 跑完後，依序執行 `scripts/03_preference_by_sensation.py` 與 `scripts/04_readme_figures.py`。檔名編號就是圖號。

## 7. 尚未完成

- **等效溫度差（°C）與節能換算**：研究問題的後半「換算成冷氣設定是幾度」還沒有正式答案。
- **RQ5 因子重要性**：只有探索結果（[regional_eda.md](regional_eda.md) 第 4 節）。
- **RQ6 其餘項目**：用中國與 Scales 資料重跑同一流程、量表語意、年代比較。

完整清單見 [methodology 第 9 節](../docs/methodology.md#9-尚未完成的項目)。
