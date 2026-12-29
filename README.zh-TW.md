# Evidence Verifier｜證據與資料查核

[English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

這是一項可重複使用的 Agent Skill，協助核對事實主張、數據及計算是否具有可追溯的原始證據。適用於報告、研究筆記、試算表、文章及日常作業資料，不限特定產業或儲存平台。

**版本：** 1.1.0-rc.3（測試預覽版） · **授權：** [MIT](LICENSE)

## 實際檔案試用

本分支為預覽版，[正式版仍是 v1.0.0](https://github.com/duolccloud/personal-ai-skills/releases/tag/v1.0.0)。

- 下載 [入門報告](tests/evidence-verifier/rc3/examples/beginner/input/report.md)、[Excel 原始資料](tests/evidence-verifier/rc3/examples/beginner/input/dispatch_final.xlsx) 及 [SKILL.md](skills/evidence-verifier/SKILL.md)，上傳至新的 AI 對話，只需說：**幫我檢查這份報告的數字是否與原始資料一致。**
- [實際輸出](tests/evidence-verifier/rc3/examples/beginner/sample-output.md)、[更多範例](tests/evidence-verifier/rc3/README.zh-TW.md)。試用時勿上傳範例答案。
- 優先顯示異常、原值與查核值各自來源、重要證據及不能證明的事項，依需求調整呈現深度，不增加操作模式。
- [預覽版驗證與已知限制](tests/evidence-verifier/rc3/EVALUATION.zh-TW.md)。歡迎透過 [Issues](https://github.com/duolccloud/personal-ai-skills/issues) 回饋實際使用情形，不需分享機密資料。

## 一分鐘上手

### 1. 下載技能

開啟 [SKILL.md](skills/evidence-verifier/SKILL.md)，使用 GitHub 的下載按鈕儲存檔案。將它與待查核報告及原始資料一起上傳到支援檔案附件的 AI 對話。單次使用不需安裝。

### 2. 試做簡單範例

以下為虛構測試資料。假設兩筆數據使用相同會計口徑，且屬於同一年相鄰月份。

| 月份 | 營收（新台幣） |
|---|---:|
| 2 月 | 10,000,000 |
| 3 月 | 12,000,000 |

**待查核主張：** 3 月營收較 2 月成長 30%。

在已附上 Skill 的對話中，複製上方表格及主張，再輸入：

> 幫我檢查這份報告的數字是否與原始資料一致。

### 3. 預期結果

- 判定：Contradicted（原主張有誤）
- 報告成長率：30%
- 正確成長率：20%
- 算式：（12,000,000 − 10,000,000）／10,000,000 × 100% = 20%
- 證據：原始表格的 2 月及 3 月營收列。

此範例用來展示預期的查核形式，不保證每次任務的結果都正確。

## 主要功能

- 核對資料口徑、單位、期間、公布時間及版本是否符合主張。
- 重新計算重要數字，區分實際觀察值、計算值、估計值及解讀。
- 辨識同源轉載、過時版本、未解矛盾及證據缺漏。
- 提出勘誤及不確定性，不擅自改寫正式資料。

## 重複使用

若 AI 平台支援 [Agent Skills 開放標準](https://agentskills.io/specification)，可依平台說明匯入或安裝整個 [skills/evidence-verifier/](skills/evidence-verifier/) 資料夾。若不支援，則每次查核時附上 SKILL.md 及相關原始證據即可。

技能本身不要求特定連接器、外部程式、付費服務、網路存取或多代理環境。是否能取得外部證據，取決於平台能力與使用者權限。它不會自行執行交易、修改來源、代替使用者決策、發送報告或發布內容。

## 測試與限制

專案包含 10 組獨立合成案例、4 組多文件測試案例、預期判定及本地 Python 評分工具。測試資料放在技能資料夾之外，日常使用時不會載入。

請參閱[測試說明](tests/evidence-verifier/README.md)及[評估報告](tests/evidence-verifier/EVALUATION.md)。候選版及正式版共完成 49 個 AI 代理測試任務，評估區分實際行為、評分器檢查及尚未測試的平台。跨平台安裝及實際外部證據蒐集尚未經獨立驗證，實驗結果亦不足以證明普遍的正確率提升。

## 授權

採用 [MIT License](LICENSE)。測試素材均為合成資料，不包含私人原始檔案、內部專案引用、憑證或專有交易規則。

[正式發布 v1.0.0](https://github.com/duolccloud/personal-ai-skills/releases/tag/v1.0.0)
