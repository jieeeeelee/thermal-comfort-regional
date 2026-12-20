# 冷氣該開幾度，全世界都一樣嗎？

**Should Air Conditioners Be Set the Same Everywhere? How Likely People in Different Regions Feel Warm at the Same Indoor Temperature**

數據分析之計算統計學 期末專題

## 摘要

**為什麼做**：各國開始規定冷氣的最低溫度，但很少有人先確認，不同地區的人在同樣室溫下感受是否相同。**怎麼做**：我們用 ASHRAE 全球熱舒適資料庫的 105,417 筆現場量測與問卷（70 篇研究、27 國），以四種方式定義「地區」，比較室溫相同時回報「偏暖」的機率，並以研究為單位計算不確定性。**結果**：在 26 °C 且控制季節、建築用途與空調模式後，熱帶比溫帶低 17.6 個百分點 [9.0, 26.0]，歐洲比亞洲高 31.7 個百分點 [20.9, 40.6]。**限制**：改問「想不想更涼」後，這些差距大多無法確認。**所以目前不能推論各地區需要不同的冷氣設定溫度。**

| 研究問題 | 回答 | 依據 |
|---|---|---|
| **RQ1** 室溫相近時，各地區的熱感受分布一樣嗎？ | 不一樣。24 至未滿 27 °C 時，溫帶 41.3% 回答偏暖，熱帶 20.6% | [圖 2–8](#42-rq1熱感受與舒適溫度的分布) |
| **RQ2** 把室溫分布調成一樣後，差距還在嗎？ | 還在。熱帶比溫帶低 18.3 個百分點 [10.5, 24.5] | [圖 9–10](#43-rq2室溫相同時的偏暖機率) |
| **RQ3** 再控制季節、建築用途與空調模式後呢？ | 還在。低 17.6 個百分點 [9.0, 26.0]，冷氣與自然通風建築方向一致 | [圖 11–13](#44-rq3控制其他因子後的地區差) |
| **RQ4** 各地區對升溫的反應一樣嗎？ | 熱帶的評分升得較快，每度多 0.065 分 [0.031, 0.096]，但是否大到有實際意義未定 | [圖 14–17](#45-rq4溫度敏感度與中性溫度) |
| **延伸** 覺得偏暖，就是想降溫嗎？ | 多半是，但不是全部。「稍暖」的人有 75% 想更涼、22% 想維持原狀 | [圖 21–22](#47-覺得偏暖等於想降溫嗎) |

方括號內是 95% 信賴區間（CI）。

## 目錄

1. [研究動機與問題](#1-研究動機與問題)
2. [資料](#2-資料)：來源、篩選、地區的四種定義
3. [分析方法](#3-分析方法)：流程、方法一覽、判讀規則
4. [結果與解讀](#4-結果與解讀)：25 張圖，依研究問題排列，每張都附分析的問題、統計方法與結果解讀
5. [討論](#5-討論)：綜合回答、可能的解釋、建議與限制
6. [重現分析](#6-重現分析)：安裝、執行順序、專案結構
7. [參考資料](#7-參考資料)

附錄：[A 資料集與前處理細節](#附錄-a資料集與前處理細節)、[B 專案紀錄](#附錄-b專案紀錄)

想查每個比較的完整數字，或選擇報告的主體方案，請看 [reports/README.md](reports/README.md)。

## 1. 研究動機與問題

### 1.1 為什麼要問這個問題

辦公室與教室裡，同一個冷氣溫度常常有人喊熱、有人喊冷。冷氣該開幾度，現在也是政策問題：

- **政府開始訂數字，但各國不同。** 2026 年 3 月起，孟加拉、柬埔寨、馬來西亞、菲律賓、新加坡、斯里蘭卡相繼規定辦公室冷氣的最低溫度，介於 24 至 26 °C（IEA, 2026）。經濟部能源署要求營業場所冷氣不低於 26 °C，並建議設定 26 至 28 °C，理由是每調高 1 °C 約省 6% 的冷氣用電。我們沒有找到這些數字依「當地使用者在幾度會覺得熱」訂定的公開依據。
- **冷房用電成長很快，而且主要在亞洲。** 全球冷房用電自 2015 年成長 50%，達約 2,900 TWh，約占年用電 10%，卻占尖峰用電 30%（IEA, 2026）。到 2050 年，超過 80% 的冷房用電需求會出現在新興與開發中經濟體（IEA, 2025）；印度、中國、印尼三國就占全球冷房用電成長的一半（IEA, 2018）。獨立研究也推估，全球有冷氣的家戶比例將從 27% 增加到 41%，其中東南亞增加約 9,600 萬戶（Falchetta et al., 2024）。
- **調高溫度要行得通，使用者必須仍覺得舒適。** 如果各地區的人在同樣室溫下感受不同，把一地的標準搬到另一地，可能太熱，也可能冷得超過需要而浪費用電。

### 1.2 研究缺口

冷氣建築採用的 PMV 舒適公式全世界同一套，沒有地區或氣候參數；ASHRAE 55 的適應性模型會依室外溫度調整，但只適用自然通風建築。這等於假設：只要室溫、濕度、衣著等條件相同，任何地方的人感覺都一樣。既有研究對這個假設有三點不足：

1. **一次只看一個因子。** 比較地區時沒有同時控制季節、建築類型與空調模式，看到的差異可能只是樣本組成不同。
2. **結果難以用在政策。** 多半報告中性溫度差幾度，很少直接回答「設在 26 °C 時，有多少比例的人會覺得熱」。
3. **沒有排除翻譯問題。** 「稍暖」在不同語言裡的意思可能不同，差異也許只是問卷用字造成的。

本專題處理前兩點：把地區、室溫、空調模式、季節與建築用途放進同一個模型，並用「偏暖的機率」表達結果。第三點只做了初步檢查（圖 20–22、圖 25），還沒有答案。

### 1.3 研究問題

> **在同樣的室溫、季節、建築與冷氣使用條件下，不同地區的人覺得偏暖的機率差多少？差異換算成冷氣設定溫度是幾度？**

前半題已有正式結果，後半題（換算成 °C）尚未實作。拆成下列問題：

| # | 研究問題 | 主要方法 | 結果 | 狀態 |
|---|---|---|---|---|
| RQ1 | 室溫、熱感受與建築舒適溫度的分布，在各地區有何不同？ | 敘述統計、ECDF、KS、Welch t、MLE 配適、相關 | [4.2](#42-rq1熱感受與舒適溫度的分布) | ✅ |
| RQ2 | 室溫相同時，偏暖的機率是否不同？ | 條件機率、直接標準化 | [4.3](#43-rq2室溫相同時的偏暖機率) | ✅ |
| RQ3 | 控制季節、建築用途與空調模式後，差異是否仍在？ | Logistic Regression＋模型標準化 | [4.4](#44-rq3控制其他因子後的地區差) | ✅ |
| RQ4 | 各地區對升溫的反應是否不同？中性溫度差幾度？ | 交互作用迴歸、簡單線性迴歸 | [4.5](#45-rq4溫度敏感度與中性溫度) | ✅（等效溫度差未做） |
| RQ5 | 哪些因子最影響熱感受？ | drop-one ΔR² | [4.8](#48-對照資料與探索階段) | 🔶 只有探索結果 |
| RQ6 | 結論可靠嗎？ | 混合效果模型、換樣本、換結果變數、其他資料對照 | [4.6](#46-穩健性)–[4.8](#48-對照資料與探索階段) | 🔶 以其他資料重跑與語意檢驗未做 |

## 2. 資料

### 2.1 資料來源

| 資料集 | 在本專題的角色 | 紀錄數 | 建築／調查單位 | 研究來源 | 國家 | 年份 |
|---|---|---:|---:|---:|---:|---|
| ASHRAE Global Thermal Comfort Database II v2.1 | **主資料**，RQ1–RQ4 全部使用 | 105,417 | 802 棟 | 70 篇研究 | 27 | 1982–2021 |
| Chinese Thermal Comfort Dataset | 對照：只比較同溫區間的偏暖比例 | 41,977 | 343 棟擬建築 | 7 個貢獻單位 | 1（48 城市） | 2001–2021 |
| The Scales Project | 對照：其他國家與各語言的用字，只在探索階段使用 | 5,003 | 134 個場次 | 38 城市 | 25 | 2017–2018 |

每筆 ASHRAE 紀錄是一位受訪者當下的問卷，加上同時量到的室內環境。各資料集的內容、授權與限制見[附錄 A](#附錄-a資料集與前處理細節)，欄位定義見 [data/README.md](data/README.md)。

#### ASHRAE 資料包含哪些國家？

分析用的 105,417 筆來自 27 國，以英國和印度最多，兩國合計約占四成：

| 洲 | 國家（紀錄數） | 合計 |
|---|---|---:|
| 亞洲 | 印度 18,639、中國 6,243、巴基斯坦 4,149、馬來西亞 2,298、伊朗 1,971、日本 1,272、泰國 1,151、新加坡 1,034、印尼 996、南韓 530、菲律賓 277 | 38,560 |
| 歐洲 | 英國 25,350、希臘 1,931、葡萄牙 1,558、義大利 1,553、德國 1,046、瑞典 939、法國 480、丹麥 168、斯洛伐克 168、比利時 85 | 33,278 |
| 美洲 | 美國本土 8,994、巴西 7,352、加拿大 2,711、墨西哥 1,417 | 20,474 |
| 大洋洲 | 澳洲 7,980、美國夏威夷 3,544 | 11,524 |
| 非洲 | 突尼西亞 1,581 | 1,581 |

夏威夷照 ASHRAE 的標籤列在大洋洲，但國家仍算美國，所以合計是 27 國。主資料沒有台灣。分組看的是建築所在地的緯度，不是國家：熱帶有 11 國、溫帶有 22 國，其中印度、美國、中國、澳洲、巴西、墨西哥兩邊都有。各國的建築數、研究數與熱帶、溫帶筆數見 [data/README.md](data/README.md#ashrae-資料包含哪些國家)。

#### 為什麼需要 Chinese Thermal Comfort Dataset？

**用另一個資料來源，檢查「亞洲受訪者較少回答偏暖」是不是只在 ASHRAE 才看得到。** 它是外部對照，不進入主模型；拿掉它，RQ1–RQ4 的數字都不會變。選它是因為 ASHRAE 的中國樣本只有 6,243 筆、7 個城市，這份有 41,977 筆、48 個城市，而且同樣有室內溫度與熱感受評分，可以直接比較。

在 24、26、28 °C，中國資料的偏暖比例都低於 ASHRAE 其他國家，方向一致（[圖 23](#圖-23中國資料的同溫對照)）。但兩個資料庫有部分紀錄重複，不是完全獨立的驗證；季節與建築組成也不同，所以只作描述。它只有中國的資料，不能用來證明熱帶與溫帶的差異。

### 2.2 篩選與主要變數

**篩選流程**：原始 109,033 筆 → 通過建築品質檢核 108,235 筆 → 熱感受評分有效且有室內溫度 **105,417 筆**。RQ3、RQ4 另外要求季節、建築用途與空調模式齊全，使用 **103,807 筆**（66 篇研究）。

| 變數 | 定義 |
|---|---|
| 熱感受評分（TSV） | 七級：−3 冷、−2 涼、−1 稍涼、0 中性、+1 稍暖、+2 暖、+3 熱。約 6.6% 是小數，保留原值 |
| **偏暖** | 評分 ≥ +1 |
| 想更涼 | 溫度偏好題回答 cooler，約 81% 的紀錄有填 |
| 室溫 | 室內操作溫度（°C）。原始欄位只有 41,966 筆，其餘依序用 (空氣溫度＋輻射溫度) ÷ 2（28,836 筆）、黑球溫度（2,058 筆）、空氣溫度（32,557 筆）補齊，與原始值的差見 [methodology 4.6](docs/methodology.md#46-資料篩選與缺值)。只用原始值的結果列為穩健性檢查 |
| 空調模式 | 冷氣（AC）、混合（MM）、自然通風（NV） |
| 季節 | 熱季、冷季、過渡季 |
| 建築用途 | 辦公室、教室、住宅、其他 |

### 2.3 地區的四種定義

「地區」沒有唯一的分法，所以同一個問題用四種並列方案回答，流程與推論規則完全相同，結果全部列出，不依顯著與否挑選。括號內是研究數。

| 方案 | 組別（研究數） | 用途與限制 |
|---|---|---|
| A 洲別 | 亞洲 33、歐洲 15、美洲 15、大洋洲 7、非洲 1 | 直接對應各國政策；洲內混合不同氣候 |
| B 緯度帶 × 地形 | 溫帶丘陵 15、山地 22、平原 31；熱帶丘陵 7、山地 8、平原 15 | 檢查結果是否隨地形改變；20,019 筆無法判定地形，只在本方案排除 |
| **B′ 緯度帶** | 溫帶 55、熱帶 22 | 每組研究數最多，**本頁用它示範**；以南北緯 23.5° 為界，只是粗略的氣候分類 |
| C Köppen 氣候主類 | C 溫帶 44、A 熱帶 19、B 乾燥 10、D 冷溫帶 9 | 氣候依據最直接；由資料庫的氣候標籤對照，未逐點核對 |

## 3. 分析方法

### 3.1 分析流程

```mermaid
flowchart LR
    A["資料清理<br/>109,033 → 105,417 筆"] --> B["RQ1 描述分布<br/>熱感受、舒適溫度"]
    B --> C["RQ2 讓室溫相同<br/>直接標準化"]
    C --> D["RQ3 再控制其他因子<br/>Logistic Regression"]
    D --> E["RQ4 升溫反應<br/>交互作用迴歸"]
    E --> F["穩健性<br/>換模型、換樣本"]
    F --> G["延伸<br/>改問想不想更涼"]
```

每一步都在排除前一步留下的疑問：分布不同，會不會只是室溫不同（RQ2）？會不會是季節或建築不同（RQ3）？差距是固定的，還是隨溫度改變（RQ4）？結論是不是某一種做法造成的（穩健性）？覺得暖，是不是就想降溫（延伸）？

### 3.2 統計方法一覽

| 統計方法 | 回答什麼 | 為什麼用它 | 圖 |
|---|---|---|---|
| 敘述統計、條件分布、交叉表 | 資料長什麼樣子 | 先看原始差異與各組組成 | 1–4、22、23、25 |
| ECDF、雙樣本 KS 檢定、Welch t 檢定 | 兩組舒適溫度的分布與平均差多少 | 不假設分布形狀，也不假設變異數相等 | 5、6 |
| MLE 配適、AIC、QQ 圖 | 舒適溫度適合哪一種分布 | 決定後面能不能依賴分布假設 | 7 |
| Pearson（Fisher z）、Spearman、Kendall 相關 | 舒適溫度與緯度、室外溫度的關係 | 同時看線性與等級關係 | 8 |
| 條件機率、直接標準化（全機率定理） | 室溫分布相同時的偏暖比例 | 熱帶的室溫本來就比較高，要先調成一樣 | 9、10 |
| Logistic Regression（MLE）＋模型標準化 | 26 °C 的調整後機率差 | 結果是「偏暖／不偏暖」；換算成百分點比勝算比容易理解 | 11–13、20、21 |
| 多元線性迴歸與交互作用 | 每升高 1 °C，評分增加多少 | 直接比較兩組的斜率 | 14、15 |
| 簡單線性迴歸、信賴與預測區間 | 中性溫度，以及能不能預測個人 | 區分「群體平均」與「個人回答」 | 16、17 |
| 混合效果模型、換樣本、逐一剔除研究 | 結論是否依賴某一種做法 | 用另一種方式處理同研究紀錄彼此相關 | 18–20 |
| 群聚 Bootstrap（以研究為單位，2,000 次） | 估計值有多不確定 | 見 3.3 | 9–15、17–22 |
| drop-one ΔR² | 哪些因子解釋力最大 | 決定要聚焦哪些因子 | 24 |

公式、假設與選擇理由見 [docs/methodology.md](docs/methodology.md)。

### 3.3 不確定性與判讀規則

- **以研究為單位重抽。** 同一篇研究共用團隊、儀器、城市與問卷，紀錄彼此不獨立。若一筆一筆重抽，會把 105,417 筆當成同樣多份獨立證據，低估不確定性。所以每次在各組內抽「整篇研究」，重複 2,000 次，取第 2.5 與 97.5 百分位數作為 95% CI。任一組少於 4 篇研究時，只報點估計，不報 CI（圖中為空心點）。
- **看差距大小，不看 p 值。** 樣本超過十萬筆，p 值幾乎都會顯著。我們訂出實務門檻：機率差 5 個百分點、評分差 0.25、斜率差每度 0.05 分、溫度差 1 °C，再看 CI 落在哪裡：

| CI 的位置 | 判讀 |
|---|---|
| 整段超過門檻 | **實務上重要** |
| 不含 0，但跨過門檻 | 不為 0，是否達門檻無法確定 |
| 含 0，也含門檻 | 資料不足以判斷（**不等於沒有差異**） |
| 整段在正負門檻之間 | 實務上等價 |

### 3.4 哪些因子放進模型

主角是地區，比較基準是室溫。季節、建築用途與空調模式會同時影響「樣本屬於哪一組」和「感受」，所以要控制。衣著是人適應溫度的方式，控制它會把要比較的差異扣掉，所以不放。開電扇也是覺得熱之後的行為；濕度、風速與代謝率又各缺 4% 至 12%，四項（含衣著）都要齊全會少掉約兩成紀錄、21 篇研究，所以主分析都不放，另做[補充試算](#補充試算加入衣著風速濕度與代謝率)確認結論不受影響。

## 4. 結果與解讀

每張圖下方固定列出三件事：**分析的問題、統計方法、結果解讀**，最後附上來源程式、結果表與 notebook 的原始圖（依方案 A、B、B′、C 連結）。每個研究問題先以方案 B′（熱帶與溫帶）說明，再列出四種方案。列名「B｜熱帶丘陵」表示方案 B 的熱帶丘陵組。差距一律是「第一組 − 參考組」。

### 4.1 樣本組成

先看各組的樣本像不像。不像的話，後面的比較就需要控制。

#### 圖 1　各組的空調模式與季節組成

![四種分組方案各組的空調模式與季節比例，冷氣建築的占比從 B 乾燥 13% 到 D 冷溫帶 61%](reports/figures/readme/01_composition.png)

- **分析的問題**：各組的空調模式與季節比例一樣嗎？如果不一樣，直接比較各組會混進什麼？
- **統計方法**：敘述統計。各組紀錄的列百分比交叉表，不做檢定。
- **結果解讀**：**各組的組成差很多，所以後面必須控制這些因子。** 冷氣建築占大洋洲 52.2%、亞洲 21.0%；占 D 冷溫帶 60.9%、B 乾燥 12.7%；非洲 96.9% 是自然通風。熱帶與溫帶的冷氣比例相近（30.1% 與 31.0%），差別在混合模式（35.1% 與 20.6%）。季節也不同，例如 D 冷溫帶有 59.4% 在冷季調查。空調模式的缺值集中在 D 冷溫帶（11.1%）與亞洲（4.0%），這些紀錄不進入 RQ3、RQ4。
- **來源**：[`01`](notebooks/01_rq1_distributions.ipynb) 第 1.1 節 → `rq1_composition.csv`

### 4.2 RQ1：熱感受與舒適溫度的分布

**小結**：熱帶與亞洲的受訪者較少回答偏暖，建築的舒適溫度也較高。但他們所處的室溫本來就比較高，這一節的差異還不能當成地區效果。

#### 圖 2　室溫與建築舒適溫度

![四種方案各組的室溫與建築舒適溫度盒鬚圖，兩者的中位數幾乎相同](reports/figures/readme/02_temperature_boxes.png)

- **分析的問題**：受訪當下的室溫，在各組本來就一樣嗎？建築的舒適溫度呢？
- **統計方法**：敘述統計（中位數、四分位距、盒鬚圖）。舒適溫度用 Griffiths 法：個人舒適溫度 = 室溫 − 評分 ÷ G，同棟取平均，每棟至少 20 筆、一棟一票。主要用 G = 0.5，另以 0.33 與 0.25 檢查敏感度。
- **結果解讀**：**起點就不同。** 室溫中位數熱帶 26.5 °C、溫帶 23.5 °C；亞洲 26.2 °C，其他洲 22.7 至 23.9 °C。直接比較評分會把室溫的差別算進去，所以 RQ2 先讓室溫一致。舒適溫度的中位數也是熱帶 26.5 °C、溫帶 23.5 °C，和室溫幾乎相同：實測斜率只有每度 0.1 至 0.3 分，小於 G = 0.5，修正量很小，估計值會貼近受訪者所處的室溫。**所以舒適溫度較高，不能直接解讀成偏好較熱。** G 改為 0.25 後，熱帶（26.2 °C）仍高於溫帶（23.1 °C）。
- **來源**：[`01`](notebooks/01_rq1_distributions.ipynb) 第 1.1、1.3 節 → `rq1_summary.csv`、`rq1_building_comfort.csv`；原始圖：室溫 [A](reports/figures/continent/01_RQ1_operative_temperature.png) [B](reports/figures/latitude_terrain/01_RQ1_operative_temperature.png) [B′](reports/figures/latitude/01_RQ1_operative_temperature.png) [C](reports/figures/climate/01_RQ1_operative_temperature.png)；舒適溫度 [A](reports/figures/continent/01_RQ1_building_comfort_temperature.png) [B](reports/figures/latitude_terrain/01_RQ1_building_comfort_temperature.png) [B′](reports/figures/latitude/01_RQ1_building_comfort_temperature.png) [C](reports/figures/climate/01_RQ1_building_comfort_temperature.png)

#### 圖 3　室溫相近時的七級熱感受：熱帶與溫帶

![24 至未滿 27 °C 的七級熱感受分布，溫帶 41.3% 回答偏暖，熱帶 20.6%](reports/figures/readme/03_tsv_distribution.png)

- **分析的問題**：室溫都在 24 至未滿 27 °C 時，熱帶與溫帶的回答分布一樣嗎？
- **統計方法**：敘述統計（條件分布）。先限制室溫區間，再算各級的比例。偏暖比例與平均用原始評分計算；畫圖時，小數評分歸到最近的一級。
- **結果解讀**：**溫帶有 41.3% 回答偏暖，熱帶只有 20.6%。** 明顯偏熱（評分 ≥ +2）也是溫帶較多（16.2% 對 6.5%），平均評分為 +0.47 對 −0.19。熱帶的回答集中在「中性」與「稍涼」。這一步只粗略限制室溫，還沒有控制季節、建築與空調模式。圖中紅色區塊合計是 42.8% 與 22.3%，略高於上面的數字，因為 0.5 至 1 之間的小數評分畫在 +1。
- **來源**：[`01`](notebooks/01_rq1_distributions.ipynb) 第 1.2 節 → `rq1_tsv_24_27.csv`、`rq1_tsv_shares_24_27.csv`；原始圖：[A](reports/figures/continent/01_RQ1_thermal_sensation_24_to_27.png) [B](reports/figures/latitude_terrain/01_RQ1_thermal_sensation_24_to_27.png) [B′](reports/figures/latitude/01_RQ1_thermal_sensation_24_to_27.png) [C](reports/figures/climate/01_RQ1_thermal_sensation_24_to_27.png)

#### 圖 4　室溫相近時的七級熱感受：四種方案

![四種方案在 24 至未滿 27 °C 的七級分布，歐洲偏暖最多，亞洲與熱帶較少](reports/figures/readme/04_tsv_all_schemes.png)

- **分析的問題**：換成洲別、地形或氣候分組，室溫相近時的分布還有差別嗎？
- **統計方法**：與圖 3 相同，四種方案各做一次。
- **結果解讀**：**偏暖比例最高的是歐洲 53.1%，最低的是熱帶丘陵 17.9%。** 洲別中，亞洲 21.1% 最低，美洲 30.8%、大洋洲 34.0%；非洲 47.5% 只來自 1 篇研究。三種地形中，熱帶（17.9% 至 22.4%）都低於溫帶（32.2% 至 40.5%）。氣候分組中，A 熱帶 20.9% 與 B 乾燥 22.5% 低於 C 溫帶 42.7% 與 D 冷溫帶 38.2%。歐洲連「明顯偏熱」也特別多（25.8%）。
- **來源**：[`01`](notebooks/01_rq1_distributions.ipynb) 第 1.2 節 → `rq1_tsv_24_27.csv`、`rq1_tsv_shares_24_27.csv`；原始圖：[A](reports/figures/continent/01_RQ1_thermal_sensation_24_to_27.png) [B](reports/figures/latitude_terrain/01_RQ1_thermal_sensation_24_to_27.png) [B′](reports/figures/latitude/01_RQ1_thermal_sensation_24_to_27.png) [C](reports/figures/climate/01_RQ1_thermal_sensation_24_to_27.png)

#### 圖 5　建築舒適溫度的累積分布：熱帶與溫帶

![建築舒適溫度的累積分布，中位數溫帶 23.5 °C、熱帶 26.5 °C](reports/figures/readme/05_comfort_ecdf.png)

- **分析的問題**：兩組建築的舒適溫度，是整個分布都不同，還是只有平均不同？
- **統計方法**：ECDF 呈現整個分布；雙樣本 KS 檢定的 D 是兩條曲線的最大垂直差距；Welch t 比較平均。檢定分別以建築與研究為單位，結論以研究為準。
- **結果解讀**：**熱帶的曲線幾乎全程在右邊，代表差別不只在平均。** KS 的 D = 0.52（熱帶 133 棟、溫帶 318 棟）。以研究為單位，熱帶平均高 3.3 °C [2.2, 4.3]；以建築為單位是 2.8 °C [2.3, 3.3]。後者的區間較窄，是因為把同一研究的建築當成獨立樣本，會高估把握程度。舒適溫度受當下室溫影響（見圖 2），這個差距同樣不等於偏好。
- **來源**：[`07`](notebooks/07_course_methods.ipynb) 第 7.1 節 → `course_two_sample.csv`；原始圖：[A](reports/figures/continent/07_ecdf_comfort.png) [B](reports/figures/latitude_terrain/07_ecdf_comfort.png) [B′](reports/figures/latitude/07_ecdf_comfort.png) [C](reports/figures/climate/07_ecdf_comfort.png)

#### 圖 6　建築舒適溫度的累積分布：四種方案

![四種方案的建築舒適溫度累積分布，亞洲與熱帶的曲線偏右](reports/figures/readme/06_ecdf_all_schemes.png)

- **分析的問題**：其他分組方式下，舒適溫度的分布也不同嗎？
- **統計方法**：與圖 5 相同，四種方案各做一次。下列差距都以研究為單位。
- **結果解讀**：**亞洲與熱帶的曲線偏右。** 歐洲比亞洲低 2.7 °C [0.9, 4.5]，大洋洲低 2.0 °C [0.5, 3.6]，美洲低 1.9 °C [0.6, 3.3]。三種地形中，熱帶都比溫帶高 3.0 至 3.4 °C。A 熱帶比 C 溫帶高 3.1 °C [1.8, 4.3]。D 冷溫帶與 C 溫帶看不出差別（−0.4 °C [−1.8, +0.9]）。B 乾燥比 C 溫帶高 2.7 °C，但以建築為單位只有 0.9 °C，可見結果會受「一棟一票」或「一篇研究一票」影響。
- **來源**：[`07`](notebooks/07_course_methods.ipynb) 第 7.1 節 → `course_two_sample.csv`；原始圖：[A](reports/figures/continent/07_ecdf_comfort.png) [B](reports/figures/latitude_terrain/07_ecdf_comfort.png) [B′](reports/figures/latitude/07_ecdf_comfort.png) [C](reports/figures/climate/07_ecdf_comfort.png)

#### 圖 7　舒適溫度適合哪一種分布

![各組建築舒適溫度的 QQ 圖，每格標示 AIC 最低的分布](reports/figures/readme/07_qq_fit.png)

- **分析的問題**：建築舒適溫度可以用常態、對數常態或 Gamma 分布描述嗎？
- **統計方法**：最大概似估計（MLE）配適三種分布，以 AIC 選出相對最好的一種，再用 QQ 圖與 KS 適合度檢查。只做至少 20 棟建築的組。
- **結果解讀**：**沒有一種分布適合所有組別。** 15 組中，AIC 最低的是常態 6 組、對數常態 6 組、Gamma 3 組。多數組別三種分布的 AIC 相差不到 4，分不出優劣；只有亞洲（常態）與美洲（對數常態）差距明顯。即使選了最好的一種，美洲、熱帶平原、A 熱帶與 C 溫帶的 KS 適合度 p 值仍小於 0.05，QQ 圖的兩端也偏離斜線。所以組間比較改用不假設分布的 ECDF 與 Bootstrap。
- **來源**：[`07`](notebooks/07_course_methods.ipynb) 第 7.2 節 → `course_mle_fit.csv`；原始圖：[A](reports/figures/continent/07_qq_comfort.png) [B](reports/figures/latitude_terrain/07_qq_comfort.png) [B′](reports/figures/latitude/07_qq_comfort.png) [C](reports/figures/climate/07_qq_comfort.png)

#### 圖 8　舒適溫度與緯度、室外溫度的相關

![建築舒適溫度對緯度與室外滑動平均溫度的散布圖，深色點為研究平均](reports/figures/readme/08_correlations.png)

- **分析的問題**：舒適溫度和所在地的緯度、室外溫度有關嗎？
- **統計方法**：Pearson 相關，95% CI 用 Fisher z 轉換，以研究平均為單位；另以 Spearman 與 Kendall 等級相關核對。
- **結果解讀**：**緯度越高，舒適溫度越低；室外越熱，舒適溫度越高。** 與緯度 r = −0.60 [−0.73, −0.42]（70 篇研究），與室外滑動平均溫度 r = +0.62 [+0.41, +0.77]（49 篇有紀錄）。Spearman 為 −0.66 與 +0.78，方向相同。這和「人會適應當地氣候」的說法相符，但有一部分是計算方式造成的：舒適溫度貼近室溫，而自然通風建築的室溫會跟著室外溫度變動。
- **來源**：[`07`](notebooks/07_course_methods.ipynb) 第 7.4 節 → [`course_correlations.csv`](reports/tables/common/course_correlations.csv)；原始圖：[全部建築](reports/figures/common/07_comfort_correlations.png)

### 4.3 RQ2：室溫相同時的偏暖機率

**小結**：把室溫分布調成一樣後，熱帶仍比溫帶少 18.3 個百分點。RQ1 看到的差距不只是室溫高低造成的。

#### 圖 9　偏暖比例與室溫標準化：熱帶與溫帶

![左為 24、26、28 °C 的實際偏暖比例，右為室溫標準化後溫帶 37.8%、熱帶 19.4%](reports/figures/readme/09_warm_share.png)

- **分析的問題**：把兩組的室溫分布調成一樣後，偏暖比例還有差嗎？
- **統計方法**：左圖是條件機率 P(偏暖 | 室溫 ±0.5 °C)。右圖用全機率定理做直接標準化：把 22–30 °C 分成四段，兩組都乘上同一組權重。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次），另以 Dirichlet Bootstrap 與逐一剔除研究核對。
- **結果解讀**：**差距不只是室溫高低造成的。** 24、26、28 °C 時，溫帶的實際偏暖比例是 33.7%、45.9%、53.3%，熱帶是 13.2%、22.8%、33.9%。標準化後，溫帶 37.8%、熱帶 19.4%，熱帶少 18.3 個百分點 [10.5, 24.5]，整個區間超過 5 個百分點的門檻。Dirichlet Bootstrap 的區間 [11.6, 24.8] 相近；每次剔除一篇研究，差距都在 14.1 至 19.3 之間。
- **來源**：[`02`](notebooks/02_rq2_warm_probability.ipynb) 第 2.2 節 → `rq2_observed.csv`、`rq2_standardized.csv`、`rq2_contrasts.csv`；原始圖：[A](reports/figures/continent/02_RQ2_warm_probability.png) [B](reports/figures/latitude_terrain/02_RQ2_warm_probability.png) [B′](reports/figures/latitude/02_RQ2_warm_probability.png) [C](reports/figures/climate/02_RQ2_warm_probability.png)

各政策溫度點的實際偏暖比例（各溫度 ±0.5 °C，**未控制其他因子**）：

| 室溫 | 亞洲 | 歐洲 | 熱帶 | 溫帶 |
|---|---:|---:|---:|---:|
| 24 °C | 14% | 42% | 13% | 34% |
| 26 °C | 24% | 60% | 23% | 46% |
| 28 °C | 33% | 63% | 34% | 53% |

#### 圖 10　偏暖比例與室溫標準化：四種方案

![四種方案各組在三個溫度的偏暖比例，以及室溫標準化後的比例](reports/figures/readme/10_warm_share_all_schemes.png)

- **分析的問題**：換一種分組，室溫一致後差距還在嗎？
- **統計方法**：與圖 9 相同，四種方案各做一次；同一方案內各組使用相同權重。任一組少於 4 篇研究時不報 CI。
- **結果解讀**：**不管怎麼分，差距大多還在。** 標準化後，亞洲 19.6%、歐洲 47.4%、美洲 31.3%、大洋洲 32.1%；A 熱帶 19.7%、B 乾燥 22.3%、C 溫帶 39.8%、D 冷溫帶 35.2%。可報 CI 的 10 個比較中，8 個整段超過門檻；熱帶平原 − 溫帶平原（−13.1 [−23.7, −4.5]）不為 0，但未必達門檻；只有 D 冷溫帶 − C 溫帶（−4.6 [−13.6, +9.9]）無法判斷。
- **來源**：[`02`](notebooks/02_rq2_warm_probability.ipynb) 第 2.2 節 → `rq2_observed.csv`、`rq2_standardized.csv`、`rq2_contrasts.csv`；原始圖：[A](reports/figures/continent/02_RQ2_warm_probability.png) [B](reports/figures/latitude_terrain/02_RQ2_warm_probability.png) [B′](reports/figures/latitude/02_RQ2_warm_probability.png) [C](reports/figures/climate/02_RQ2_warm_probability.png)

### 4.4 RQ3：控制其他因子後的地區差

**小結**：這是本專題的主結果。再控制季節、建築用途與空調模式後，差距幾乎沒有縮小（熱帶 − 溫帶由 −18.3 變為 −17.6）。

#### 圖 11　26 °C 的調整後偏暖機率差：熱帶 − 溫帶（主結果）

![控制季節、建築用途與空調模式後的偏暖機率差：全部 −17.6、冷氣 −24.6、自然通風 −19.1](reports/figures/readme/11_adjusted_difference.png)

- **分析的問題**：再控制季節、建築用途與空調模式後，同樣 26 °C 的差距還在嗎？冷氣建築裡也一樣嗎？
- **統計方法**：Logistic Regression（MLE），自變數為室溫、季節、建築用途、空調模式與組別。再做模型標準化：把每筆紀錄的室溫都設為 26 °C，分別當成熱帶與溫帶預測一次，平均後相減。冷氣與自然通風另外各自配適。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次）。
- **結果解讀**：**差距沒有消失：熱帶回報偏暖的機率低 17.6 個百分點 [9.0, 26.0]。** 冷氣建築低 24.6 [9.8, 33.9]，自然通風建築低 19.1 [7.0, 30.0]，三個區間都超過 5 個百分點的門檻。冷氣溫度的規定管的是冷氣建築，所以這一列和政策最相關。每次剔除一篇研究，全部建築的差距仍在 13.3 至 19.7 之間。改用線性迴歸直接比較評分，熱帶低 0.53 分 [0.36, 0.70]，結論相同。
- **來源**：[`03`](notebooks/03_rq3_adjusted.ipynb) 第 3.2 節 → `rq3_contrasts.csv`；原始圖：[A](reports/figures/continent/03_RQ3_adjusted_warm_probability_at_26C.png) [B](reports/figures/latitude_terrain/03_RQ3_adjusted_warm_probability_at_26C.png) [B′](reports/figures/latitude/03_RQ3_adjusted_warm_probability_at_26C.png) [C](reports/figures/climate/03_RQ3_adjusted_warm_probability_at_26C.png)

#### 圖 12　26 °C 的調整後偏暖機率差：四種方案

![四種分組方案在 26 °C 的調整後偏暖機率差與 95% CI](reports/figures/readme/12_four_schemes.png)

- **分析的問題**：結論會不會只是熱帶與溫帶這種分法造成的？
- **統計方法**：與圖 11 的全部建築相同，四種方案各做一次。任一組少於 4 篇研究時不報 CI。
- **結果解讀**：**方向一致：亞洲、熱帶與乾燥氣候的受訪者，在 26 °C 較少說自己偏暖。** 差距最大的是歐洲 − 亞洲，+31.7 [+20.9, +40.6]。但不是每個比較都夠確定，判讀整理如下表。加入組別後，線性模型的 R² 在四種方案都只增加約 0.03（例如洲別由 0.155 到 0.187）：組間的平均差距明顯，但個人之間的差異大多不是地區能解釋的。
- **來源**：[`03`](notebooks/03_rq3_adjusted.ipynb) 第 3.1、3.2 節 → `rq3_contrasts.csv`、`rq3_tests.csv`；原始圖：[A](reports/figures/continent/03_RQ3_adjusted_warm_probability_at_26C.png) [B](reports/figures/latitude_terrain/03_RQ3_adjusted_warm_probability_at_26C.png) [B′](reports/figures/latitude/03_RQ3_adjusted_warm_probability_at_26C.png) [C](reports/figures/climate/03_RQ3_adjusted_warm_probability_at_26C.png)

| 判讀 | 比較 |
|---|---|
| 實務上重要（整個 CI 超過 5 個百分點） | 歐洲 − 亞洲、美洲 − 亞洲、熱帶丘陵 − 溫帶丘陵、熱帶 − 溫帶、A 熱帶 − C 溫帶、B 乾燥 − C 溫帶 |
| 不為 0，但是否達門檻無法確定 | 大洋洲 − 亞洲、熱帶山地 − 溫帶山地、熱帶平原 − 溫帶平原 |
| 資料不足以判斷 | D 冷溫帶 − C 溫帶 |
| 只有 1 篇研究，不報 CI | 非洲 − 亞洲 |

各方案、各空調模式的完整數字見 [reports/README.md](reports/README.md#43-rq3控制其他因子後的地區差)。

#### 圖 13　分空調模式的調整後差距：四種方案

![四種方案分全部、冷氣與自然通風建築的調整後偏暖機率差](reports/figures/readme/13_adjusted_by_cooling.png)

- **分析的問題**：只看冷氣建築，或只看自然通風建築，各方案的差距還在嗎？
- **統計方法**：與圖 11 相同，依空調模式分層，各自配適模型。分層後研究數變少，少於 4 篇不報 CI。
- **結果解讀**：**冷氣建築中，有 3 個比較整段超過門檻：** 美洲 − 亞洲（+26.8 [+10.8, +38.6]）、熱帶 − 溫帶（−24.6）與 A 熱帶 − C 溫帶（−25.7 [−35.0, −5.5]）。B 乾燥 − C 溫帶在自然通風建築很明顯（−25.8 [−38.4, −8.3]），在冷氣建築只有 −3.5 [−30.4, +19.7]，無法判斷。歐洲的冷氣建築有 11,751 筆，卻只來自 3 篇研究，因此不報 CI，**歐洲與亞洲的差距不能直接用來談冷氣政策**。
- **來源**：[`03`](notebooks/03_rq3_adjusted.ipynb) 第 3.2 節 → `rq3_contrasts.csv`；原始圖：[A](reports/figures/continent/03_RQ3_adjusted_warm_probability_at_26C.png) [B](reports/figures/latitude_terrain/03_RQ3_adjusted_warm_probability_at_26C.png) [B′](reports/figures/latitude/03_RQ3_adjusted_warm_probability_at_26C.png) [C](reports/figures/climate/03_RQ3_adjusted_warm_probability_at_26C.png)

### 4.5 RQ4：溫度敏感度與中性溫度

**小結**：熱帶組較少覺得暖，不是因為對溫度遲鈍；升溫時，他們的評分反而上升得較快。

#### 圖 14　溫度敏感度的差距：熱帶 − 溫帶

![每升高 1 °C 的評分增加量差：全部 +0.065，自然通風 +0.074](reports/figures/readme/14_slope_difference.png)

- **分析的問題**：熱帶組較少覺得暖，是因為對溫度變化比較不敏感嗎？
- **統計方法**：多元線性迴歸，加入「室溫 × 組別」交互作用，其係數就是兩組的斜率差；同時控制季節、建築用途與空調模式（空調模式也可改變斜率）。另做只用自然通風建築的版本。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次），門檻為每度 0.05 分。
- **結果解讀**：**不是，方向剛好相反。** 室溫每升高 1 °C，熱帶組的評分比溫帶組多增加 0.065 [0.031, 0.096]。自然通風建築中，熱帶每度增加 0.200 分、溫帶 0.126 分，相差 0.074 [0.030, 0.121]。所以熱帶組是在 26 °C 附近評分較低，升溫時則追得較快。兩個區間都跨過 0.05 的門檻，差異是否大到有實際意義還不能確定。
- **來源**：[`04`](notebooks/04_rq4_sensitivity.ipynb) 第 4.1 節 → `rq4_slope_differences.csv`、`rq4_group_slopes_nv.csv`；原始圖：[A](reports/figures/continent/04_RQ4_slope_differences.png) [B](reports/figures/latitude_terrain/04_RQ4_slope_differences.png) [B′](reports/figures/latitude/04_RQ4_slope_differences.png) [C](reports/figures/climate/04_RQ4_slope_differences.png)

#### 圖 15　溫度敏感度的差距：四種方案

![四種方案的斜率差，緯度分組多為正值，洲別與氣候分組的區間包含 0](reports/figures/readme/15_slopes_all_schemes.png)

- **分析的問題**：其他分組方式，也看得出敏感度不同嗎？
- **統計方法**：與圖 14 相同，四種方案各做一次。
- **結果解讀**：**只有緯度分組看得出來。** 熱帶山地 − 溫帶山地為 +0.079 [+0.040, +0.133]，平原 +0.067 [+0.025, +0.099]，丘陵的區間剛好碰到 0（+0.078 [−0.000, +0.135]）。整段超過門檻的只有自然通風的平原（+0.114 [+0.050, +0.231]）。洲別與氣候分組的區間都包含 0，無法分辨差異是評分整體平移，還是對溫度的反應不同。
- **來源**：[`04`](notebooks/04_rq4_sensitivity.ipynb) 第 4.1 節 → `rq4_slope_differences.csv`；原始圖：[A](reports/figures/continent/04_RQ4_slope_differences.png) [B](reports/figures/latitude_terrain/04_RQ4_slope_differences.png) [B′](reports/figures/latitude/04_RQ4_slope_differences.png) [C](reports/figures/climate/04_RQ4_slope_differences.png)

#### 圖 16　自然通風建築的簡單線性迴歸

![四種方案各組的評分對室溫迴歸線，熱帶的線較陡](reports/figures/readme/16_nv_regression.png)

- **分析的問題**：只用室溫，能把評分預測到什麼程度？
- **統計方法**：簡單線性迴歸（最小平方法），只用自然通風建築。計算平均反應的信賴區間與個人回答的預測區間。公式假設每筆紀錄獨立，所以算出的區間偏窄，斜率的不確定性以研究層級 Bootstrap 為準。
- **結果解讀**：**能比較群體平均，不能預測個人。** 熱帶每升高 1 °C 增加 0.195 分、溫帶 0.130 分，但 R² 只有 0.20 與 0.19。同樣 26 °C，個人評分的 95% 預測區間在溫帶是 −1.7 至 +2.7，在熱帶是 −2.2 至 +2.0，都橫跨四級以上。其他方案的 R² 也多在 0.09 至 0.44 之間；非洲 0.57，但只有 1 篇研究。
- **來源**：[`07`](notebooks/07_course_methods.ipynb) 第 7.3 節 → `course_regression_nv.csv`；原始圖：[A](reports/figures/continent/07_regression_nv.png) [B](reports/figures/latitude_terrain/07_regression_nv.png) [B′](reports/figures/latitude/07_regression_nv.png) [C](reports/figures/climate/07_regression_nv.png)

#### 圖 17　熱中性溫度

![各組在冷氣、混合與自然通風建築的中性溫度，冷氣建築多數無法估計](reports/figures/readme/17_neutral_temperature.png)

- **分析的問題**：平均評分剛好為 0（不冷不熱）的室溫，各組差幾度？
- **統計方法**：每個「組別 × 空調模式」各做一條簡單線性迴歸，中性溫度 = −截距 ÷ 斜率。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次）。少於 500 筆、室溫四分位距小於 2 °C、只有 1 篇研究，或斜率 CI 下界不超過 0.05 時不估計。
- **結果解讀**：**自然通風建築中，熱帶的中性溫度比溫帶高約 5 °C**：熱帶 26.7 °C [25.9, 27.8]、溫帶 21.9 °C [20.6, 23.5]；亞洲 25.2 °C [24.1, 26.1]、歐洲 20.3 °C [16.0, 21.7]。歐洲的區間很寬，因為斜率小，截距稍有變動就會被放大。冷氣建築只有部分組別能估計，例如熱帶 25.8 °C [25.1, 26.6]、亞洲 25.9 °C [25.1, 26.8]；溫帶與歐洲的冷氣室溫太集中，無法估計。中性溫度是「不冷不熱」的室溫，不是建議的冷氣設定值。
- **來源**：[`04`](notebooks/04_rq4_sensitivity.ipynb) 第 4.2 節 → `rq4_neutral_temperature.csv`；原始圖：[A](reports/figures/continent/04_RQ4_neutral_temperature.png) [B](reports/figures/latitude_terrain/04_RQ4_neutral_temperature.png) [B′](reports/figures/latitude/04_RQ4_neutral_temperature.png) [C](reports/figures/climate/04_RQ4_neutral_temperature.png)

### 4.6 穩健性

**小結**：換模型、換溫度來源、拿掉任何一篇研究，或再控制衣著、風速、濕度與代謝率，主結果都成立。但把題目改成「想更涼」，差距就無法確認，這點在 4.7 節接著討論。

#### 圖 18　換模型、換樣本：熱帶 − 溫帶

![三種做法的偏暖機率差：主分析 −17.6、混合效果模型 −15.3、只用原始操作溫度 −19.6](reports/figures/readme/18_robustness.png)

- **分析的問題**：主結果會不會是某一種模型、補齊的溫度，或某一篇研究造成的？
- **統計方法**：三種檢查：(1) 線性機率混合模型，以「研究 × 組別」為隨機截距，CI 用 Wald 法；(2) 只留原始欄位就有操作溫度的紀錄，重做主分析；(3) 逐一剔除研究。
- **結果解讀**：**三種做法的結論相同。** 主分析 −17.6、混合模型 −15.3 [−22.6, −7.9]、只用原始操作溫度 −19.6 [−32.3, −7.7]，都整段超過門檻。第二種檢查把熱帶的研究從 22 篇減到 9 篇、溫帶從 51 篇減到 25 篇，所以區間變寬。邏輯斯混合模型的點估計為 −20.4，也相近。
- **來源**：[`06`](notebooks/06_robustness.ipynb) 第 6.1、6.2 節 → `sens_outcomes.csv`、`mixed_models.csv`、`rq3_contrasts.csv`；原始圖：[A](reports/figures/continent/06_mixed_vs_bootstrap.png) [B](reports/figures/latitude_terrain/06_mixed_vs_bootstrap.png) [B′](reports/figures/latitude/06_mixed_vs_bootstrap.png) [C](reports/figures/climate/06_mixed_vs_bootstrap.png)

#### 圖 19　混合效果模型與主分析對照：四種方案

![四種方案的評分差、偏暖機率差與斜率差，主分析與混合模型並列](reports/figures/readme/19_mixed_vs_bootstrap.png)

- **分析的問題**：其他方案改用混合效果模型，結論也不變嗎？
- **統計方法**：線性混合模型（REML）估計評分差，線性機率混合模型估計偏暖機率差，兩者以「研究 × 組別」為隨機截距；斜率差另加隨機斜率。邏輯斯混合模型因變分近似會低估不確定性，只核對點估計。
- **結果解讀**：**偏暖機率差穩定，斜率差較不穩定。** 線性機率混合模型的 11 個比較，方向都和主分析相同；可報 CI 的 10 個中，只有 D 冷溫帶 − C 溫帶包含 0（−0.2 [−12.7, +12.3]）。歐洲 − 亞洲從 +31.7 降到 +26.1 [+17.6, +34.5]，仍超過門檻。斜率差則有 4 個比較方向改變（美洲、非洲、熱帶丘陵與 D 冷溫帶），所以 RQ4 的結論要比 RQ3 保守。
- **來源**：[`06`](notebooks/06_robustness.ipynb) 第 6.2、6.3 節 → `mixed_models.csv`；原始圖：[A](reports/figures/continent/06_mixed_vs_bootstrap.png) [B](reports/figures/latitude_terrain/06_mixed_vs_bootstrap.png) [B′](reports/figures/latitude/06_mixed_vs_bootstrap.png) [C](reports/figures/climate/06_mixed_vs_bootstrap.png)

#### 圖 20　換樣本、換結果變數：四種方案

![四種方案在五種設定下的調整後差距，換成想更涼後多數區間包含 0](reports/figures/readme/20_sensitivity_outcomes.png)

- **分析的問題**：只用原始溫度、把「偏暖」改得更嚴格，或改問「想更涼」，結論還成立嗎？
- **統計方法**：與圖 11 的全部建築相同，每次只換一項：樣本（原始操作溫度、有填溫度偏好者），或結果變數（評分 ≥ +2、想更涼）。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次）。
- **結果解讀**：**換樣本方向不變，換題目差距就縮小。** 只用原始操作溫度時，研究從 66 篇減到 31 篇，方向都相同但區間變寬。門檻改為 ≥ +2 後，沒有一個比較整段超過 5 個百分點。改問「想更涼」後，主分析中超過門檻的 6 個比較，CI 全部包含 0；唯一不含 0 的是大洋洲 − 亞洲（+10.3 [+0.6, +18.8]），但 Holm 校正後 p = 0.12。用同一批有填偏好的人改回「偏暖」，這 6 個比較又都超過門檻，**所以差別主要來自題目，不是樣本**。
- **來源**：[`06`](notebooks/06_robustness.ipynb) 第 6.1 節 → `sens_outcomes.csv`；原始圖：[A](reports/figures/continent/06_sensitivity_outcomes.png) [B](reports/figures/latitude_terrain/06_sensitivity_outcomes.png) [B′](reports/figures/latitude/06_sensitivity_outcomes.png) [C](reports/figures/climate/06_sensitivity_outcomes.png)

#### 補充試算：加入衣著、風速、濕度與代謝率

- **分析的問題**：熱帶組較少回答偏暖，會不會只是因為穿得較少、風較大，或其他沒放進模型的條件？
- **統計方法**：與圖 12 相同的 Logistic Regression 與模型標準化，多放衣著量、風速、相對濕度、代謝率四個連續變數。四個變數都有紀錄的是 82,223 筆（45 篇研究），所以先用同一批樣本算「不加」的結果，再和「加入」比較。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次）。
- **結果解讀**：**差距縮小一些，但還在。** 熱帶 − 溫帶從 −16.9 [−26.8, −7.6] 變為 −14.5 [−23.6, −6.7]，仍整段超過門檻。四種方案中，加入前後的點估計最多相差 4.1 個百分點，可報 CI 的 9 個比較判讀都沒有改變。在 26 °C 附近，兩組的衣著量（中位數：熱帶 0.62、溫帶 0.57 clo）與風速（0.11、0.10 m/s）很接近，熱帶的濕度反而較高（58% 對 46%），所以熱帶較少說偏暖，不像是穿得少或風大造成的。熱帶與溫帶在山地、平原的比較變得無法判斷，但不加變數時就已經如此，原因是樣本減少。各方案的數字見 [reports/README.md](reports/README.md#補充試算加入衣著風速濕度與代謝率)。
- **限制**：這是看過主要結果後才補做的試算，不取代主分析。衣著與風速是人覺得熱之後也會改變的條件，控制它們會扣掉一部分原本要比較的差異。
- **來源**：[`05_covariate_check.py`](scripts/05_covariate_check.py) → [`covariate_check.csv`](reports/tables/common/covariate_check.csv)、[`covariate_summary.csv`](reports/tables/common/covariate_summary.csv)

### 4.7 覺得偏暖，等於想降溫嗎？

**小結**：不完全相等。這是把結果用到冷氣政策之前，最需要注意的一點。

#### 圖 21　「覺得偏暖」與「想更涼」的差距：熱帶 − 溫帶

![同一批受訪者，覺得偏暖的差距 −17.7，想更涼的差距 −3.9](reports/figures/readme/21_warm_vs_cooler.png)

- **分析的問題**：熱帶組較少覺得偏暖，代表他們也較少想降溫嗎？
- **統計方法**：與圖 11 相同的模型與標準化，只用有填溫度偏好的紀錄，並把結果變數從「評分 ≥ +1」換成「想更涼」。兩列用同一批人。95% CI 用以研究為單位、依組分層的群聚 Bootstrap（重抽 2,000 次）。
- **結果解讀**：**不能這樣推論。** 同一批人中，「覺得偏暖」的差距是 −17.7 個百分點 [−27.2, −8.7]，「想更涼」的差距只有 −3.9 [−13.4, +5.9]，區間包含 0。這代表資料不足以判斷兩組的降溫需求是否不同，不代表兩組相同。
- **來源**：[`06`](notebooks/06_robustness.ipynb) 第 6.1 節 → `sens_outcomes.csv`；原始圖：[A](reports/figures/continent/06_sensitivity_outcomes.png) [B](reports/figures/latitude_terrain/06_sensitivity_outcomes.png) [B′](reports/figures/latitude/06_sensitivity_outcomes.png) [C](reports/figures/climate/06_sensitivity_outcomes.png)

#### 圖 22　各級熱感受的溫度偏好

![26 °C 附近各級感受的溫度偏好：稍暖者 75% 想更涼、22% 維持原狀](reports/figures/readme/22_preference_by_sensation.png)

- **分析的問題**：說自己「稍暖」的人，都想降溫嗎？
- **統計方法**：交叉表與條件比例 P(想更涼 | 熱感受)，取 25.5 至 26.5 °C 有填溫度偏好的紀錄。95% CI 用以研究為單位的群聚 Bootstrap（重抽 2,000 次）。這是描述統計，沒有控制其他因子。
- **結果解讀**：**多半想，但不是全部。** 說「稍暖」的人有 75.4% 想更涼 [71.3, 78.8]，21.8% 想維持原狀。覺得越熱，想更涼的比例越高（「暖」87.3%、「熱」94.2%）。反過來，沒有說偏暖的人也有 17.2% 想更涼，其中熱帶 21.5% [14.5, 27.5]、溫帶 11.4% [7.9, 17.1]（圖中未畫，見結果表）。這可能是圖 21 差距縮小的原因之一，但兩個區間重疊，只能當作線索。
- **來源**：[`03_preference_by_sensation.py`](scripts/03_preference_by_sensation.py) → [`preference_by_sensation.csv`](reports/tables/common/preference_by_sensation.csv)

### 4.8 對照資料與探索階段

**小結**：中國資料的方向與主結果一致。探索階段的結果用來決定研究焦點；圖 24、25 的樣本較小（ASHRAE 41,846 筆，只取原始操作溫度並排除中國），**數字不能和前面的正式結果直接比較**。

#### 圖 23　中國資料的同溫對照

![中國資料與 ASHRAE 其他國家在三個溫度的偏暖比例，以及中國資料依 Class 拆開](reports/figures/readme/23_china.png)

- **分析的問題**：換一批獨立蒐集的中國受訪者，也是較少回答偏暖嗎？
- **統計方法**：敘述統計（條件比例），各溫度 ±0.5 °C。兩庫有部分重複紀錄，所以不合併，ASHRAE 一側排除中國。沒有控制季節與建築。
- **結果解讀**：**方向一致，但資料內部不均勻。** 中國資料在 24、26、28 °C 的偏暖比例為 24.4%、21.4%、37.7%，都低於 ASHRAE 其他國家的 29.5%、36.2%、43.7%。不過中國資料在 24 °C 反而高於 26 °C，主要來自 Class I（35.7% 對 15.0%），Class II 與 III 則是 26 °C 較高。可見各來源的季節與建築組成會影響比例，這裡只作描述。
- **來源**：[`01_china_profile.ipynb`](data/01_china_profile.ipynb) → [`china_profile.csv`](data/processed/china_profile.csv)

#### 圖 24　探索階段：哪些因子最重要

![左為各因子的 drop-one ΔR²，中為各溫度區間的偏暖比例，右為七級分布](reports/figures/readme/24_eda_factors.png)

- **分析的問題**：影響熱感受的因子很多，為什麼聚焦在地區與室溫？
- **統計方法**：左圖是多元線性迴歸的 drop-one ΔR²：拿掉一個因子後，R² 下降多少（完整模型 R² = 0.242，31,839 筆）。中、右圖是條件機率與七級分布。
- **結果解讀**：**室溫最重要（ΔR² = 0.117），地區第二（0.027）**，大於風速（0.011）與其他因子。空調模式、建築類型與季節的 ΔR² 很小，仍要控制，是因為它們在各組的組成差很多（圖 1）。中、右圖與正式結果方向相同：每個溫度區間中，亞洲的偏暖比例都最低。
- **來源**：[`02_regional_eda.py`](scripts/02_regional_eda.py) → [regional_eda.md](reports/regional_eda.md)；原始圖：[各溫度偏暖比例](reports/figures/eda_warm_prob_by_temp.png)、[七級分布](reports/figures/eda_tsv_distribution_24_27.png)

#### 圖 25　探索階段：其他資料、年代與語言

![左為三套資料的偏暖比例，中為各國不同年代的中性溫度，右為各語言把字詞放在量尺上的位置](reports/figures/readme/25_eda_other_data.png)

- **分析的問題**：其他資料、不同年代，或問卷翻譯不同，會不會改變看法？
- **統計方法**：敘述統計。左圖為三套資料在 24 至 27 °C 的偏暖比例；中圖對各國、各年代做簡單線性迴歸，求評分為 0 的室溫；右圖取各語言把「中性、稍暖、暖」放在 0–100 尺上的中位數。
- **結果解讀**：**其他資料方向大致相同，但語意差異還不能排除。** Scales 資料中，亞洲 15.2% 也低於歐洲 32.0%，但美洲只有 6.9%，排序和 ASHRAE 不同，而且美洲與非洲只有 145 與 50 筆。同一國不同年代的中性溫度有變化，例如英國從 21.0 °C 到 20.0 °C，但年代和研究者分不開，不能說是人變了。「稍暖」的位置從英文、簡中的 62 到日文、阿拉伯文的 68：如果某種語言的「稍暖」聽起來比較熱，那裡的人就會較少勾選。
- **來源**：[`02_regional_eda.py`](scripts/02_regional_eda.py) → [regional_eda.md](reports/regional_eda.md)

## 5. 討論

### 5.1 綜合回答

1. **同樣室溫下，各地區回報偏暖的機率確實不同。** 差距在控制室溫分布（RQ2）、再控制季節、建築與空調模式（RQ3）、換成混合模型之後都還在。熱帶 − 溫帶在冷氣與自然通風建築內都成立，是四種方案中證據最完整的比較。
2. **差距會隨溫度改變。** 熱帶組在 26 °C 附近評分較低，升溫時上升較快。所以同一個差距不能直接套用到所有溫度。
3. **「較少覺得暖」不等於「較不需要冷氣」。** 改問想不想更涼後，資料不足以判斷熱帶與溫帶是否不同。

### 5.2 可能的解釋

資料和下列解釋都相容，但本研究無法分辨是哪一種：

- **長期適應**：習慣較熱環境的人，對同樣溫度的評分較低。舒適溫度隨緯度與室外溫度變化（圖 8）和這個說法相符，但其中一部分來自計算方式。
- **量表用字**：各語言的「稍暖」意思不完全相同（圖 25）。換成「想更涼」後差距縮小（圖 20、21），也和這個解釋相容。
- **沒有納入的條件**：再控制衣著、風速、濕度與代謝率後，差距仍有 14.5 個百分點（[補充試算](#補充試算加入衣著風速濕度與代謝率)），所以這四項頂多解釋一小部分。但地區和研究團隊、年代高度重疊，其他沒有紀錄的條件仍可能有影響。

### 5.3 意義與建議

- **對冷氣政策**：26 °C 時，實際回報偏暖的比例在亞洲是 24%，在歐洲是 60%（未控制其他因子）。引用其他地區的舒適調查來訂本地溫度時，要先確認兩地的人在同樣室溫下感受相近。
- **對調查設計**：把「你現在覺得冷還是熱？」和「你希望更涼、維持原狀，還是更暖？」分開問。**訂冷氣溫度時，除了問「熱不熱」，也要問「想不想變」。**
- **對分析方法**：十萬筆資料只來自 70 篇研究。歐洲的冷氣建築有 11,751 筆，卻只有 3 篇研究，光看筆數會高估證據。

### 5.4 研究限制

- 地區以調查地點定義，不代表國籍或人種；本研究是觀察資料，不推論生理差異或因果關係。
- 地區和研究者、國家、年代高度重疊，控制變數只能處理「有量到的」差異。例如非洲只有突尼西亞 1 篇研究。
- 研究數才是推論的瓶頸：105,417 筆來自 70 個研究，最大的一篇占 18%。分空調模式後，部分組別少於 4 篇，只報點估計。
- 操作溫度約六成由同義欄位補齊，其中 32,557 筆只有空氣溫度，沒有包含輻射的影響。
- TSV ≥ +1 在 ASHRAE 55 中仍屬可接受範圍，不等於不舒適：26 °C 附近回答「稍暖」的人，有 68.6% 覺得室溫可以接受（1,129 筆，[結果表](reports/tables/common/acceptability_by_sensation.csv)）；操作溫度也不等於冷氣面板設定。
- 緯度帶與 Köppen 主類都是粗略的氣候分類；氣候標籤未以 Köppen 圖層逐點核對。
- Chinese dataset 沒有建築編號，擬建築可能把不同建築合併；Scales 的室溫多為空氣溫度，不是操作溫度。
- 主題是在看過資料後才聚焦的，分組方案也是之後才增加，所以 RQ 的檢定屬「事先寫好、但資料已被看過」的半驗證性分析，報告中會如實說明。

### 5.5 尚未完成

- **等效溫度差與節能換算**：把地區差換算成 °C，再對照節能幅度。可用的參考值：能源署的每 1 °C 約省 6%；Hoyt et al. (2015) 的 22.2 → 25 °C 約減少 29%；IEA (2026) 指出 26 °C 加電扇可以和單開冷氣 24 °C 一樣舒適，用電約少 25%；IEA (2025) 估計新加坡隔熱良好的建築 24 → 26 °C 約省 30%（工程估算）。換算結果高度依賴斜率的假設，目前沒有正式數字。
- **用其他資料重跑**：以中國與 Scales 資料重跑同一流程。Scales 有 152 位有室溫紀錄的台灣受訪者，可以直接對照。
- **量表用字**：以 Scales 的語意題，檢驗各語言用字不同能解釋多少差距。
- **其他**：因子重要性的正式分析、年代比較、夏威夷改列美洲。

## 6. 重現分析

### 6.1 安裝與執行

```bash
# 1. 依 .python-version 與 uv.lock 建立或同步專案環境
uv sync --locked

# 2. 原始資料已在 repo 的 data/raw/；若要重新下載：uv run --locked python scripts/00_download_data.py --force

# 3. 正式分析：依序執行 notebooks（03 約 15 分鐘、06 約 30 分鐘；05 最後執行，產生 Word 報告）
for nb in data/00_clean data/01_china_profile \
          notebooks/01_rq1_distributions notebooks/02_rq2_warm_probability \
          notebooks/03_rq3_adjusted notebooks/04_rq4_sensitivity \
          notebooks/06_robustness notebooks/07_course_methods notebooks/05_build_report; do
  uv run --locked jupyter nbconvert --to notebook --execute --inplace "$nb.ipynb" || break
done

# 重畫 README 的圖（在 notebooks 之後執行，需要系統有中文字型）
uv run --locked python scripts/03_preference_by_sensation.py
uv run --locked python scripts/04_readme_figures.py

# 補充試算：加入衣著、風速、濕度與代謝率（約 8 分鐘）；05_build_report 會讀取結果，重跑後請再執行一次 05
uv run --locked python scripts/05_covariate_check.py

# 以下為探索階段，重跑正式分析不需要
# 4. 資料盤點（品質檢查），產生 data/processed/chinese_clean.csv
uv run --locked python scripts/01_data_inventory.py

# 5. 地區差異的探索性分析（B = 200 約 30–40 分鐘，bootstrap 次數可用 --B 調整）
uv run --locked python scripts/02_regional_eda.py --B 200
```

所有指令都在 `Final_project/` 根目錄執行。第 3 步的迴圈是 bash 語法（Windows 請用 Git Bash），也可以在 Jupyter 中依序開啟執行。

### 6.2 執行順序與產出

| 順序 | 程式 | 做什麼 | 對應的圖 |
|---|---|---|---|
| 1 | [data/00_clean.ipynb](data/00_clean.ipynb) | 核對原始檔、補齊室溫、編定四種分組，產出 [rq_analysis.csv](data/processed/rq_analysis.csv) | — |
| 2 | [data/01_china_profile.ipynb](data/01_china_profile.ipynb) | 中國資料的同溫對照 | 23 |
| 3 | [01_rq1_distributions](notebooks/01_rq1_distributions.ipynb) | RQ1：組成、室溫、七級分布、舒適溫度 | 1–4 |
| 4 | [02_rq2_warm_probability](notebooks/02_rq2_warm_probability.ipynb) | RQ2：各溫度的偏暖比例與標準化 | 9、10 |
| 5 | [03_rq3_adjusted](notebooks/03_rq3_adjusted.ipynb) | RQ3：26 °C 的調整後差距 | 11–13 |
| 6 | [04_rq4_sensitivity](notebooks/04_rq4_sensitivity.ipynb) | RQ4：斜率差與中性溫度 | 14、15、17 |
| 7 | [06_robustness](notebooks/06_robustness.ipynb) | 換樣本、換結果變數、混合效果模型 | 18–21 |
| 8 | [07_course_methods](notebooks/07_course_methods.ipynb) | KS、Welch t、MLE、簡單迴歸、相關 | 5–8、16 |
| 9 | [05_build_report](notebooks/05_build_report.ipynb) | 產生 [Word 報告](reports/thermal_comfort_RQ1-RQ4.docx)；讀取 06、07 與補充試算（第 12 列）的結果，所以最後執行 | — |
| 10 | [03_preference_by_sensation.py](scripts/03_preference_by_sensation.py) | 各級熱感受的溫度偏好 | 22 |
| 11 | [04_readme_figures.py](scripts/04_readme_figures.py) | 由結果表重畫本頁的 25 張中文圖 | 1–25 |
| 12 | [05_covariate_check.py](scripts/05_covariate_check.py) | 補充試算：加入衣著、風速、濕度與代謝率 | — |
| 探索 | [02_regional_eda.py](scripts/02_regional_eda.py) | 三套資料的探索性分析，重跑正式分析不需要 | 24、25 |

結果表寫入 `reports/tables/<方案>/`，notebook 的原始圖寫入 `reports/figures/<方案>/`，方案代號為 `continent`（A）、`latitude_terrain`（B）、`latitude`（B′）、`climate`（C）。Word 報告不手動編輯，修改方式見 [reports/README.md](reports/README.md#6-如何重跑與產生-word-報告)。

### 6.3 專案結構

```
Final_project/
├── README.md
├── pyproject.toml                # 直接依賴與 Python 相容範圍
├── uv.lock                       # uv 鎖定版本
├── requirements.txt              # 由 uv.lock 匯出
├── data/
│   ├── README.md                 # 資料來源、欄位說明、讀檔注意事項
│   ├── 00_clean.ipynb            # 清理、補齊操作溫度、編定分組欄位
│   ├── 01_china_profile.ipynb    # 中國獨立資料的同溫對照
│   ├── geography.csv             # 城市座標與地形
│   ├── geography_buildings.csv   # 建築級地點查核
│   ├── koppen_lookup.csv         # 氣候標籤 → Köppen 主類
│   ├── raw/                      # 原始資料（請勿手動修改）
│   └── processed/                # 由程式產生，請勿手動修改
├── notebooks/
│   ├── 01_rq1_distributions.ipynb     # RQ1 分布
│   ├── 02_rq2_warm_probability.ipynb  # RQ2 偏暖機率與標準化
│   ├── 03_rq3_adjusted.ipynb          # RQ3 調整後的地區差
│   ├── 04_rq4_sensitivity.ipynb       # RQ4 斜率與中性溫度
│   ├── 05_build_report.ipynb          # 產生 Word 報告（最後執行）
│   ├── 06_robustness.ipynb            # 換結果變數、混合模型
│   └── 07_course_methods.ipynb        # 課程方法
├── scripts/
│   ├── 00_download_data.py       # 下載原始資料
│   ├── 01_data_inventory.py      # 資料盤點與品質檢查（探索階段）
│   ├── 02_regional_eda.py        # 三套資料的探索性分析（探索階段）
│   ├── 03_preference_by_sensation.py  # 各級熱感受的溫度偏好（README 圖 22）
│   ├── 04_readme_figures.py      # README 的 25 張中文圖，檔名編號即圖號
│   ├── 05_covariate_check.py     # 補充試算：加入衣著、風速、濕度與代謝率
│   ├── download_geography.py     # 查詢各調查地點的地形
│   └── lib/
│       ├── schemes.py            # 四種分組方案的定義
│       ├── stats_utils.py        # 研究層級 Bootstrap、Holm、門檻判讀
│       └── adjusted.py           # RQ3、06 與補充試算共用的模型標準化
├── reports/
│   ├── README.md                 # 結果摘要、方案定義、選用建議與重跑步驟
│   ├── thermal_comfort_RQ1-RQ4.docx  # Word 報告（由 05 產生，不手動編輯）
│   ├── tables/<方案>/            # 結果表；common/ 為與方案無關的結果
│   ├── figures/<方案>/           # 圖；readme/ 為 README 用圖，eda_*.png 為探索階段
│   ├── data_inventory.md         # 盤點報告（腳本產生）
│   └── regional_eda.md           # 探索性分析報告（腳本產生）
└── docs/
    ├── methodology.md            # 統計方法：做法、公式、判讀規則與結果
    ├── literature_review.md      # 文獻整理
    ├── review_2026-12-08.md      # 專題審查與修正紀錄
    └── superpowers/specs/        # 舊版題目的設計規格（已過時，只留紀錄）
```

## 7. 參考資料

完整清單與每篇的用途見 [docs/literature_review.md](docs/literature_review.md)。主要引用：

- Földváry Ličina, V. et al. (2018). Development of the ASHRAE Global Thermal Comfort Database II. *Building and Environment*, 142, 502–512.
- Yang, L. et al. (2023). The Chinese thermal comfort dataset. *Scientific Data*, 10, 662. https://doi.org/10.1038/s41597-023-02568-3
- Schweiker, M. et al. (2019). The Scales Project, a cross-national dataset on the interpretation of thermal perception scales. *Scientific Data*, 6, 289. https://doi.org/10.1038/s41597-019-0272-6
- Wang, Z. et al. (2020). Revisiting individual and group differences in thermal comfort based on ASHRAE database. *Energy and Buildings*, 219, 110017.
- Parkinson, T., de Dear, R., & Brager, G. (2020). Nudging the adaptive thermal comfort model. *Energy and Buildings*, 206, 109559.
- Hoyt, T., Arens, E., & Zhang, H. (2015). Extending air temperature setpoints: Simulated energy savings and design considerations for new and retrofit buildings. *Building and Environment*, 88, 89–96.
- IEA (2018). *The Future of Cooling: Opportunities for energy-efficient air conditioning*. OECD/IEA. https://doi.org/10.1787/9789264301993-en
- Voswinkel, F. et al. (2025, July 28). Staying cool without overheating the energy system. IEA Commentary.
- Vautrin, A. et al. (2026, July 10). Cooling a hotter world: El Niño meets strong growth in global electricity demand. IEA Commentary.
- Falchetta, G., De Cian, E., Pavanello, F., & Sue Wing, I. (2024). Inequalities in global residential cooling energy use to 2050. *Nature Communications*, 15, 7874. https://doi.org/10.1038/s41467-024-52028-8
- 經濟部能源署（2022-07-25）新聞澄清：九年前即開始輔導營業場所冷氣不低於 26 度（文中：每調高 1 °C 約省 6% 冷氣用電）；經濟部能源署〈省電 36 計〉（冷氣建議 26–28 °C）。

## 附錄 A　資料集與前處理細節

### A.1 各資料集說明

#### 1. ASHRAE Global Thermal Comfort Database II（主資料）

| 項目 | 內容 |
|---|---|
| 是什麼 | 全球建築實測熱舒適資料庫。每一列是一位受訪者在某個時刻的投票（熱感受 TSV −3～+3、熱偏好、可接受度），同時量測室內溫度、濕度、風速、衣著、代謝率，並記錄建築類型、空調模式、季節、城市、年份 |
| 規模 | v2.1.0 共 109,033 筆、約 29 國、1982–2021 年；分析用 105,417 筆、27 國 |
| 為什麼需要 | 全世界涵蓋地區最廣、欄位最完整的熱舒適實測資料，是唯一能做跨洲比較的來源 |
| 來源與授權 | [GitHub](https://github.com/CenterForTheBuiltEnvironment/ashrae-db-II)／[Dryad](https://doi.org/10.6078/D1F671)，CC0；論文 Földváry Ličina et al. (2018) |

#### 2. Chinese Thermal Comfort Dataset（對照）

| 項目 | 內容 |
|---|---|
| 是什麼 | 中國多所大學依統一格式整理的建築實測熱舒適資料，欄位與 ASHRAE 相近 |
| 規模 | 41,977 筆、48 個城市（論文稱 49）、2001–2021 年；冬季 15,992、夏季 13,465、過渡季 12,520 筆；自然通風 19,521 筆 |
| 為什麼需要 | 用另一個資料來源檢查「亞洲受訪者較少回答偏暖」的方向（理由見 [2.1 節](#為什麼需要-chinese-thermal-comfort-dataset)）。目前只比較 24、26、28 °C 區間；用同一套方法重跑屬 RQ6，尚未實作 |
| 怎麼用 | 與 ASHRAE 的中國樣本部分重疊，兩庫不合併；同溫對照時 ASHRAE 一側排除中國。沒有建築編號，以「貢獻單位 × 城市 × 年份 × 季節 × 建築類型 × 用途 × 運轉模式」定義擬建築作為群聚單位；不比較中國內部的氣候區 |
| 來源與授權 | [OSF](https://doi.org/10.17605/OSF.IO/D465N)，[論文](https://doi.org/10.1038/s41597-023-02568-3)（Yang et al., 2023, *Scientific Data*）；OSF 未標示授權，repo 須維持 private |

#### 3. The Scales Project（第三方驗證＋量表語意）

| 項目 | 內容 |
|---|---|
| 是什麼 | 2017–2018 年在 30 國、57 個城市（論文數字；資料中有 58 個不同城市值）、21 種語言做的同一份問卷：①當下的熱感受投票與室內溫度；②請受訪者把 cold…hot 七個字詞放到 0–100 的連續尺上 |
| 規模 | 8,225 人；約 61% 有室內溫度；含中、日、韓文版本與 154 位台灣受訪者 |
| 為什麼需要 | ① 補上「其他國家、較新年份」的獨立樣本，而且所有國家用同一份問卷；② 檢驗反方解釋：如果某種語言的「slightly warm」意思比較熱，那個地區勾偏暖的人自然較少，看起來像「比較不怕熱」，其實是翻譯差異 |
| 來源與授權 | [OSF](https://doi.org/10.17605/OSF.IO/9P2GQ)，[論文](https://doi.org/10.1038/s41597-019-0272-6)（Schweiker et al., 2019, *Scientific Data*），CC0 |

#### 4. IEA 家戶冷氣普及率（背景，只用於討論）

各國家戶冷氣普及率，在「意義與貢獻」段落說明地區差異對冷氣用電的影響。不進入統計模型。①②為 IEA 圖表（CC BY 4.0），③ Household Appliances Database 適用 IEA 非 CC 條款，repo 須維持 private。

### A.2 ASHRAE 各洲的組成

紀錄數；空調模式缺 1,525 筆、季節缺 85 筆，過渡季未列。

| 地區 | 研究數 | 冷氣 AC | 混合 MM | 自然通風 NV | 熱季 | 冷季 | 主要國家 |
|---|---:|---:|---:|---:|---:|---:|---|
| 亞洲 | 33 | 8,080 | 12,485 | 16,470 | 21,387 | 17,012 | 印度、中國、巴基斯坦、馬來西亞、伊朗、日本、泰國、新加坡 |
| 歐洲 | 15 | 11,751 | 3,572 | 17,955 | 19,078 | 14,115 | 英國、希臘、葡萄牙、義大利、德國 |
| 美洲 | 15 | 6,559 | 7,637 | 6,278 | 8,579 | 10,409 | 美國、巴西、加拿大、墨西哥 |
| 大洋洲 | 7 | 6,010 | 2,172 | 3,342 | 6,758 | 4,677 | 澳洲（另含夏威夷 3,544 筆） |
| 非洲 | 1 | 49 | 0 | 1,532 | 984 | 597 | 突尼西亞 |

年代分布為 1980 年代 7,580 筆、1990 年代 44,058 筆、2000 年代 14,272 筆、2010 年代 37,337 筆、2020 年代 2,170 筆。年代與國家、研究者高度重疊，所以不放入模型，也不解釋成「人變了」。

### A.3 地點、地形與氣候的編定

[地點編碼表](data/geography.csv)保存各調查地點的座標與地形出處，絕對緯度 23.5° 與 66.5° 為分帶界線。地形取自全球地形圖層，描述城市周邊的地貌。五個原有地名的 4,801 筆紀錄，已用[建築級查核表](data/geography_buildings.csv)補回。氣候標籤依 [koppen_lookup.csv](data/koppen_lookup.csv) 對照為 Köppen 主類。

### A.4 前處理決定

| 項目 | 決定 | 理由 |
|---|---|---|
| 地區 | 四種並列方案，定義在 `scripts/lib/schemes.py` | 每種切法回答的問題略有不同；全部用同一套流程並列，不依顯著與否挑選 |
| 夏威夷 | 3,544 筆檀香山資料照 ASHRAE 標籤列為大洋洲；緯度帶與氣候方案依實際位置分組 | 地理屬大洋洲、行政屬美國；改列美洲的敏感度分析尚未做 |
| ASHRAE 中國樣本 | 保留 6,243 筆；與中國獨立資料對照時才排除 | 兩庫部分重疊（南陽 2006、哈爾濱 2009 等），所以不合併，避免同一批人出現在兩邊 |
| 品質篩選 | 只留 `quality_assurance = pass` | 資料庫自己的檢核 |
| 溫度變數 | 操作溫度 `top`；缺值依序以 (ta + tr)/2、黑球溫度、空氣溫度補齊，來源記在 `top_source` | 只用原始欄位會整篇排除 38 篇研究；只用原始操作溫度的結果另列為穩健性檢查 |
| 缺地形 | 20,019 筆只在方案 B 排除 | 多為只標「Midland」的英國研究，無法定點；洲別、緯度帶與氣候仍明確 |
| 氣候 | ASHRAE 氣候標籤依 `data/koppen_lookup.csv` 對照為 Köppen 主類 | 細類多只有 1 篇研究，不做推論；英國 Hampshire 標籤與位置不符，改列 C |
| 季節 | 統一成熱季（summer、hot/wet）／冷季（winter、cool/dry）／過渡季（spring、autumn） | 熱帶的乾、濕季與溫帶的冷、熱季意義不同，列為限制 |
| 空調模式 | AC／MM／NV；缺值 1,525 筆不推測 | 原始資料未記錄 |
| 偏暖 | TSV ≥ +1（slightly warm 以上） | 「覺得偏暖」最直覺的定義；TSV 非整數時直接比較 |
| 衣著、風速、濕度、代謝率 | 主分析不放入模型，另做補充試算 | 換衣服、開電扇是人適應溫度的方式（中介），控制它們會扣掉要比較的差異；四項齊全的紀錄也只有 82,223 筆 |
| 相依性 | 以**依組分層、以研究為單位的群聚 Bootstrap**（B = 2,000）推論，附逐一剔除研究的範圍；研究數少於 4 篇不報 CI | 同一篇研究的建築與受訪者不獨立，以建築或個人為單位會低估不確定性 |
| 實務門檻 | 偏暖機率差 5 個百分點；TSV 差 0.25；斜率差 0.05 /°C；溫度差 1 °C | 樣本大，統計顯著不代表重要 |

探索階段（`scripts/02_regional_eda.py`）的設定不同：排除 ASHRAE 中國樣本、只取原始操作溫度、只用洲別，Bootstrap 200 次；Scales 缺操作溫度時改用空氣溫度。

### A.5 考慮過但沒有採用的資料

| 資料 | 不採用的原因 |
|---|---|
| ERA5 室外氣象再分析資料 | 舊版題目（適應性模型）需要；新題目聚焦室內條件，不再需要 |
| Our World in Data 冷氣普及率 | 原始資料是 IEA 的，OWID 標示不可再散布 |
| ASHRAE Global Occupant Behavior Database | 記錄開窗、開冷氣等行為，與熱感受投票無法逐筆對應 |
| 智慧手錶熱舒適資料（Cozie） | 以新加坡為主，對地區比較幫助有限 |

## 附錄 B　專案紀錄

### B.1 改版紀錄

- 2026-12-03：與老師、助教討論後改題。舊版題目（檢驗 ASHRAE 55 適應性模型）範圍太廣，新版聚焦在地區、室溫、空調模式、季節與建築用途。舊版內容保留在 git 歷史中。
- 2026-12-07：新增依緯度帶與地形的分組，建立 RQ1–RQ4 notebooks。
- 2026-12-08：改為四種並列的分組方案，補齊操作溫度（41,966 → 105,417 筆），全面加上研究層級 CI，新增穩健性與課程方法。
- 2026-12-19：改寫 Word 報告與 reports/README.md，補上研究動機、討論與參考文獻；分析方法與結果表不變。
- 2026-12-20：本頁與 reports/README.md 依「動機、資料、方法、結果、討論」重新編排，25 張圖依研究問題重新編號，各附分析的問題、統計方法與結果解讀；新增「稍暖的人想不想更涼」的描述統計表。

### B.2 進度

- [x] 確定主題與研究問題（2026-12-03 依老師建議改版）
- [x] 下載資料、完成盤點與品質檢查
- [x] 探索性分析（[reports/regional_eda.md](reports/regional_eda.md)）
- [x] 文獻整理（[docs/literature_review.md](docs/literature_review.md)）
- [x] 研究動機的數據查證：IEA 2018 報告（含 OECD 勘誤版比對）、IEA 2025／2026 評論、Falchetta et al. 2024
- [x] 統計方法文件（[docs/methodology.md](docs/methodology.md)，依實際做法撰寫）
- [x] RQ1–RQ4 正式分析：四種分組方案、研究層級 CI、門檻判讀
- [x] 專題審查與修正（[docs/review_2026-12-08.md](docs/review_2026-12-08.md)）
- [x] 穩健性（換樣本與結果變數、混合模型）與課程方法
- [x] 由 notebook 產生 Word 報告（含研究動機、討論與參考文獻）
- [ ] 選定報告的主體方案（選用建議見 [reports/README.md](reports/README.md)）
- [ ] 等效溫度差（°C）與節能換算
- [ ] RQ5 因子重要性（目前只有探索結果）
- [ ] RQ6 其餘項目：中國與 Scales 資料重跑、量表語意、年代比較、夏威夷改列美洲
- [ ] 期末報告／簡報定稿

### B.3 待確認

- 老師上課提到的「其他國家資料」是哪一份。加入條件：要有熱感受投票與室內溫度，最好有空調模式與季節
- 報告形式（審查文件記錄的報告日為 12/21）
- IEA (2025) 引用的新加坡熱舒適研究，原始文獻是哪一篇（IEA 未列出）
- IEA *World Energy Outlook 2026* 的冷氣段落（目前只有媒體報導，不可引用）
- 其他標記【未查證】的項目（見 [docs/literature_review.md](docs/literature_review.md)）

### B.4 協作方式

- 每項工作開一個 branch（例如 `rq2-warm-prob`），完成後發 Pull Request，至少一位組員看過再合併。
- **不要手動修改** `data/raw/`；`data/processed/`、`reports/tables/`、`reports/figures/` 與 Word 報告只能由程式重新產生，改了程式就重跑並一起 commit。
- 單一檔案請保持在 50 MB 以下（GitHub 上限 100 MB）。新增依賴使用 `uv add 套件名稱`。更新相容版本時執行 `uv lock --upgrade`、`uv sync --locked`，再用 `uv export --locked --no-hashes --no-emit-project --output-file requirements.txt` 更新相容清單。
