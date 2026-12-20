# 資料說明

本專題「冷氣該開幾度，全世界都一樣嗎？」使用的資料。為什麼需要這些資料、各自扮演什麼角色，見 [../README.md](../README.md#2-資料)。

## 本次 RQ1–RQ4 資料入口

| 資料 | 用途與回查方式 |
|---|---|
| [rq_analysis.csv](processed/rq_analysis.csv) | 正式分析的唯一輸入：ASHRAE 105,417 筆、802 棟建築、70 個研究、27 國。由 [00_clean.ipynb](00_clean.ipynb) 產生，依 record_id 回查量測、building_id 回查建築。 |
| [geography.csv](geography.csv) 與 [geography_buildings.csv](geography_buildings.csv) | 先依 country、city 連結；原研究可定位者再依 building_id 補登（4,801 筆）。city 保留原地名，verified_city 為補查地名。 |
| [koppen_lookup.csv](koppen_lookup.csv) | ASHRAE 氣候標籤對照 Köppen 主類（A 熱帶、B 乾燥、C 溫帶、D 冷溫帶），供方案 C 使用；標籤與位置不符者以城市覆寫。 |
| [terrain_exclusions.csv](processed/terrain_exclusions.csv) | 無法判定地形的 20,019 筆（英國 Midland 19,895、美國 Texas 84、馬來西亞 40）。**只在方案 B 排除**，仍保留在 rq_analysis.csv。 |
| [china_profile.csv](processed/china_profile.csv) | [中國資料 notebook](01_china_profile.ipynb) 由原始 Class I–III 產製，按來源、Class 與溫度區間保留分子與分母。 |

### rq_analysis.csv 欄位

| 欄位 | 意義 |
|---|---|
| record_id、building_id | 量測與建築的原始識別碼 |
| study | 研究單位（推論的重抽單位）：publication，缺值時用 contributor |
| country、city、verified_city、location_basis | 原始地名、補查地名，以及定位依據（building review／city lookup） |
| year、latitude | 調查年份；緯度（缺值時用城市對照表） |
| latitude_band、terrain、region | 緯度帶、地形，以及兩者合併的方案 B 組別；無法判定地形時 terrain 與 region 為空 |
| continent | ASHRAE 原始洲別（方案 A） |
| climate、koppen_main | ASHRAE 氣候標籤與對照後的 Köppen 主類（方案 C） |
| season、cooling、building_type | 熱季／冷季／過渡季（Hot、Cold、Transition）；AC／MM／NV；建築用途 |
| top、top_source | 室內操作溫度（°C）與來源：original 41,966、ta_tr_mean 28,836、globe 2,058、air 32,557 筆 |
| tsv | 熱感受投票，−3～+3，保留非整數 |
| thermal_preference、thermal_acceptability | 熱偏好（約 81% 有值）、可接受度（約 61%） |
| t_mot_isd | 室外滑動平均溫度（約 59% 有值），只用於相關分析 |

RQ3、RQ4 需要 season、cooling、building_type 齊全，使用 103,807 筆。

以下說明原始資料，以及探索階段產生的檔案。

## 原始資料 `raw/`

**請勿手動修改。** 若要重新下載前三項：`python scripts/00_download_data.py --force`。IEA 檔案需手動下載。

| 資料夾／檔案 | 資料集 | 在本專題的角色 | 來源 | 下載日 |
|---|---|---|---|---|
| raw/ashrae/ | ASHRAE Global Thermal Comfort Database II v2.1.0（measurements + metadata） | **主資料**：各地區熱感受比較 | github.com/CenterForTheBuiltEnvironment/ashrae-db-II | 2026-12-03 |
| raw/chinese/ | Chinese Thermal Comfort Dataset，Class I/II/III + 主觀問卷 | **對照**：比較同溫區間的偏暖比例（用同一套方法重跑尚未實作） | doi.org/10.17605/OSF.IO/D465N | 2026-12-03 |
| raw/scales/ | The Scales Project 最終資料集 + codebook | **第三方驗證**（25 國、有室溫的 5,003 筆）與**量表語意**（各語言對「slightly warm」的理解）；目前只在探索階段使用 | doi.org/10.17605/OSF.IO/9P2GQ | 2026-12-03 |
| raw/geography/ | 地形圖層的查詢結果、補查座標（`supplement_city_locations.json`：Bangalore、Kota Kinabalu、Kinarut、Gabès）與原研究的定位紀錄 | 編定方案 B 的地形 | Esri Named Landforms of the World v2、GeoNames；由 `scripts/download_geography.py` 查詢 | 2026-12-07、2026-12-08（依 commit 日期） |
| raw/iea/iea_ac_share_by_country_2018.csv | IEA 圖表：2018 年 10 國家戶冷氣普及率（%） | 背景：只在報告的討論段落引用，不進入統計模型 | iea.org/data-and-statistics/charts/percentage-of-households-equiped-with-ac-in-selected-countries-2018 | 2026-12-03（手動） |
| raw/iea/iea_ac_by_income_quintile.csv | IEA 圖表：三區域依所得五分位的冷氣普及率（%），原始研究為 Falchetta et al. (2024) *Nat Commun*, doi.org/10.1038/s41467-024-52028-8 | 背景（同上） | iea.org/data-and-statistics/charts/estimated-air-conditioner-penetration-by-income-quintile-in-europe-central-asia-east-asia-and-pacific-and-sub-saharan-africa | 2026-12-03（手動） |
| raw/iea/iea_appliances_db_full_2026-12-03.csv | IEA Household Appliances Database 全資料（.Stat Data Explorer 下載；120 國、9 種家電、2000–2024，11,759 筆）。冷氣：普及率（%）56 國、存量（百萬台）14 國 | 背景（同上） | iea.org/data-and-statistics/data-product/household-appliances-database | 2026-12-03（手動） |
| raw/iea/owid_households-air-conditioning.metadata.json | OWID 冷氣普及率圖表的 metadata（資料本身不可下載） | 只保留出處紀錄 | ourworldindata.org/grapher/households-air-conditioning | 2026-12-03 |

> 研究動機引用的 IEA 報告與評論（The Future of Cooling 2018、2025／2026 評論）是文獻，不是資料檔，查證紀錄見 [../docs/literature_review.md](../docs/literature_review.md)。

### ASHRAE 資料包含哪些國家？

分析用的 `rq_analysis.csv` 共 105,417 筆、27 國。熱帶為南北緯 23.5° 以內。

| 洲 | 國家 | 紀錄 | 建築 | 研究 | 熱帶紀錄 | 溫帶紀錄 |
|---|---|---:|---:|---:|---:|---:|
| 亞洲 | 印度 | 18,639 | 355 | 7 | 12,031 | 6,608 |
| 亞洲 | 中國 | 6,243 | 25 | 9 | 2,318 | 3,925 |
| 亞洲 | 巴基斯坦 | 4,149 | 9 | 1 | 0 | 4,149 |
| 亞洲 | 馬來西亞 | 2,298 | 19 | 4 | 2,298 | 0 |
| 亞洲 | 伊朗 | 1,971 | 4 | 2 | 0 | 1,971 |
| 亞洲 | 日本 | 1,272 | 9 | 4 | 0 | 1,272 |
| 亞洲 | 泰國 | 1,151 | 5 | 1 | 1,151 | 0 |
| 亞洲 | 新加坡 | 1,034 | 4 | 3 | 1,034 | 0 |
| 亞洲 | 印尼 | 996 | 10 | 2 | 996 | 0 |
| 亞洲 | 南韓 | 530 | 3 | 2 | 0 | 530 |
| 亞洲 | 菲律賓 | 277 | 1 | 1 | 277 | 0 |
| 歐洲 | 英國 | 25,350 | 47 | 7 | 0 | 25,350 |
| 歐洲 | 希臘 | 1,931 | 16 | 2 | 0 | 1,931 |
| 歐洲 | 葡萄牙 | 1,558 | 6 | 1 | 0 | 1,558 |
| 歐洲 | 義大利 | 1,553 | 29 | 2 | 0 | 1,553 |
| 歐洲 | 德國 | 1,046 | 6 | 2 | 0 | 1,046 |
| 歐洲 | 瑞典 | 939 | 8 | 1 | 0 | 939 |
| 歐洲 | 法國 | 480 | 9 | 1 | 0 | 480 |
| 歐洲 | 丹麥 | 168 | 1 | 1 | 0 | 168 |
| 歐洲 | 斯洛伐克 | 168 | 2 | 1 | 0 | 168 |
| 歐洲 | 比利時 | 85 | 1 | 1 | 0 | 85 |
| 美洲 | 美國本土 | 8,994 | 35 | 9 | 0 | 8,994 |
| 美洲 | 巴西 | 7,352 | 17 | 3 | 2,125 | 5,227 |
| 美洲 | 加拿大 | 2,711 | 27 | 2 | 0 | 2,711 |
| 美洲 | 墨西哥 | 1,417 | 9 | 1 | 903 | 514 |
| 大洋洲 | 澳洲 | 7,980 | 104 | 6 | 2,267 | 5,713 |
| 大洋洲 | 美國夏威夷 | 3,544 | 12 | 1 | 3,544 | 0 |
| 非洲 | 突尼西亞 | 1,581 | 29 | 1 | 0 | 1,581 |

- 夏威夷照 ASHRAE 的標籤列在大洋洲，但國家仍算美國，所以合計是 27 國。主資料沒有台灣。分組看的是建築所在地的緯度，不是國家：熱帶有 11 國、溫帶有 22 國，其中印度、美國、中國、澳洲、巴西、墨西哥兩邊都有。
- 研究數與建築數是各國分開計算；同一篇研究可能涵蓋多國，所以研究數不能直接加總。

### 為什麼需要 Chinese Thermal Comfort Dataset？

**用另一個資料來源，檢查「亞洲受訪者較少回答偏暖」是不是只在 ASHRAE 才看得到。** 它是外部對照，不進入主模型。

選它的理由：

1. **ASHRAE 的中國樣本少**：只有 6,243 筆、7 個城市；這份有 41,977 筆、48 個城市。
2. **可以直接比較**：同樣有室內溫度與熱感受評分（−3 到 +3），能在相同室溫下算偏暖比例。

| 室溫（±0.5 °C） | 中國資料 | ASHRAE 其他國家 |
|---|---:|---:|
| 24 °C | 24.4% | 29.5% |
| 26 °C | 21.4% | 36.2% |
| 28 °C | 37.7% | 43.7% |

三個溫度下，中國資料的偏暖比例都較低，方向一致。使用時要注意：

- **不是完全獨立的驗證**：兩個資料庫有部分紀錄重複，所以不合併；對照時 ASHRAE 一側排除中國。
- **只作描述**：沒有控制季節與建築組成，而且各 Class 的結果不同（見 [china_profile.csv](processed/china_profile.csv)）。
- **不能證明熱帶與溫帶的差異**：它只有中國的資料。拿掉它，RQ1–RQ4 的數字都不會變。

## 處理後資料 `processed/`

**由程式產生，請勿手動修改。** 改了程式就重跑，並把產出一起 commit。

正式分析用的三個檔案見上方[資料入口](#本次-rq1rq4-資料入口)。下表是探索階段的檔案，正式分析不讀取：

| 檔案 | 產生方式 | 內容 |
|---|---|---|
| chinese_clean.csv | `python scripts/01_data_inventory.py` | Chinese dataset 解碼（cp950）、依欄位位置重新命名、統一類別字串；**未篩選、未去重** |
| analysis_ashrae.csv | `python scripts/02_regional_eda.py` | ASHRAE 分析樣本，41,846 筆：排除 QA fail、排除中國樣本，TSV、top、region 皆有值 |
| analysis_chinese.csv | 同上 | Chinese 分析樣本，41,977 筆：TSV 與 top 皆有值；加上擬建築編號 |
| analysis_scales.csv | 同上 | Scales 分析樣本，5,003 筆：TSV 與室溫皆有值、國家可對應到地區 |

三個 `analysis_*.csv` 欄位相同，可以直接合併：

| 欄位 | 意義 | 備註 |
|---|---|---|
| source | ASHRAE／Chinese／Scales | |
| region | asia／europe／americas／oceania／africa／china | ASHRAE 用資料庫的 `region`（夏威夷標為 oceania）；Scales 依國家對應；中國另列 china |
| country | 國家 | |
| cluster | 建築層級（探索階段敏感度分析的重抽單位） | ASHRAE：`A`＋building_id；Chinese：`C`＋擬建築編號；Scales：`S`＋調查場次 SurvID |
| study | 研究層級（**主要的重抽單位**，依地區分層） | ASHRAE：publication，缺值時用 contributor（31 個）；Chinese：contributor（7 個）；Scales：城市（38 個） |
| year | 調查年份 | |
| season3 | hot／cold／transition | 各資料庫的季節統一成三類；Scales 熱帶地區的 wet、dry、monsoon 歸 transition |
| cooling | AC／MM／NV；Chinese 另有 Heated；Scales 另有 Heated、MV | MV 為機械通風；Chinese 的對應表在 `02_regional_eda.py` 的 `CN_COOLING`，無法判斷冷暖者為缺值 |
| btype | office／classroom／residential／others | Scales 未提供，為空值 |
| tsv | 熱感受投票，−3～+3 | Scales 原為 1～7，已減 4 |
| top | 室內操作溫度（°C） | Scales 缺操作溫度時改用室內空氣溫度 `Tin` |
| top_is_air | top 是否以空氣溫度代替（只有 Scales 有值） | True = 用了 `Tin` |
| rh、vel、clo、met | 濕度、風速、衣著、代謝率 | 只在敏感度分析使用；Scales 沒有 |

**Chinese 擬建築**：資料沒有建築編號，以「貢獻單位 × 城市（`city_short`）× 年份 × 季節 × 建築類型 × 用途 × 運轉模式」定義。`01_data_inventory.py` 與 `02_regional_eda.py` 用同一個定義。

## 讀檔注意

**ASHRAE**
- measurements 的 `building_id` 要對到 metadata，合併時用 `validate="many_to_one"`。
- 國家名稱為小寫（`china`、`usa`）。
- 原始操作溫度 `top` 只有約四成有值。正式分析依序以 (ta + tr)/2、黑球溫度、空氣溫度補齊，所以保留 105,417 筆；探索階段只取原始 `top`，所以只有 41,846 筆。
- `climate` 標籤含不換行空白，比對前要先換成一般空白。
- 中國樣本與 Chinese dataset 部分重疊，不可直接合併兩庫。

**Chinese**
- CSV 第 1 列是分組標題，欄名在第 2 列（`header=1`）。
- 編碼為 cp950，℃ 等符號會亂碼，所以 `scripts/01_data_inventory.py` 依欄位位置重新命名，並用欄名開頭確認位置正確。
- 類別字串有尾端空白與拼字差異（`Sever cold zone`、`Educationnal`），已在腳本中統一。
- `code` 不是唯一鍵（965 筆重複但內容不同），以 `row_id`（類別＋ID）作為唯一鍵。

**Scales**
- 編碼為 latin1。
- 熱感受投票欄位是 `StateTSVF`（1～7）。
- 室溫優先用操作溫度 `TinOpSurv`（只有約 10% 有值），缺值時用 `Tin`（約 61% 有值）。
- 調查國家用 `SurvCountry`，國名有本地語言拼法（`Sverige`、`Polska`、`Danmark`、`Brasil`），地區對應表在 `02_regional_eda.py` 的 `SCALES_REGION`。
- 量表語意題：`Q1NeutralUnadj`、`Q1SlWarmUnadj`、`Q1WarmUnadj` 等是受訪者把字詞放在 0–100 連續尺上的位置；語言版本在 `SurvLng`。

**兩庫共通**
- TSV 都有少量非整數值（ASHRAE 正式樣本 6.6%、探索樣本 11.7%；Chinese 10.5%）。「偏暖」定義為 TSV ≥ +1，非整數直接比較。

**IEA**
- 兩個圖表 CSV 前 3 列是來源與授權說明，資料從第 4 列開始。
- `iea_ac_by_income_quintile.csv` 的分隔符號混用 `;` 與 tab，讀取時需清理。
- 資料庫 CSV 為 SDMX 長表格式：篩選 `ENDUSE == "AC"`，`METRIC` 分 `PENETRATION`（%，擁有冷氣的家戶比例）與 `STOCKS`（百萬台）；冷氣沒有 `DIFFUSION`。數值在 `OBS_VALUE`，年份在 `TIME_PERIOD`。
- **普及率的涵蓋限制**：資料庫的普及率只有 56 國，以開發中國家為主。美、日、韓、中與歐洲國家只有存量，普及率要用 2018 圖表 CSV。
- **兩個來源的數值不一致**：印度 2018 年普及率在圖表為 5%，在資料庫為 23.7%（墨西哥兩者接近：16% vs 15.2%），推測定義或調查來源不同。混用兩個來源時要標明出處。

## 授權

- ASHRAE DB II：Dryad 發布，CC0。
- Scales Project：OSF 標示 CC0 1.0。
- Chinese Thermal Comfort Dataset：OSF 專案頁未標示授權（論文發表於 Scientific Data）；repo 須維持 private，公開前再確認。`processed/` 中由它產生的檔案同樣適用。
- IEA 兩張圖表 CSV：CC BY 4.0，引用格式「IEA, <圖表標題>, IEA, Paris <網址>, Licence: CC BY 4.0」。
- IEA Household Appliances Database：屬 IEA 資料庫，**不在 CC BY 4.0 範圍**，適用 IEA「Terms of Use for Non-CC Material」，可能限制再散布；repo 公開前須移除或確認條款。
- OWID 冷氣普及率：OWID 標示不可再散布，只在報告中引用數值並註明出處，不存資料檔。
