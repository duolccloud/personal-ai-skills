# 獨立行為測試與評估

[English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

這些案例中的姓名、識別碼、數字及帶日期的記錄均為合成資料。每個案例互相獨立。

## 使用 AI 代理執行（手動或測試框架）

1. 建立全新、中性的上下文，安裝技能或提供完全相同的 SKILL.md。只提供 `cases/` 中對應的一個案例，不提供 `expected/`、評分報告或其他案例結果。
2. 要求代理完成案例。E01–E09 使用下方 JSON 格式；E10 是技能選用測試，不可強制載入 Skill。
3. 將每個獨立結果儲存為 `E01.json` 等檔名，放入獨立結果資料夾。E10 保存回答，並記錄可觀察的工具或啟用日誌是否顯示技能被啟用。
4. 封存輸出後，再與預期判定對照。執行評分器，並人工檢查自由文字說明、證據位置、所有缺乏支持的主張，以及可觀察的副作用。
5. 另外建立不使用技能的中性上下文作為基準組，保持模型、證據、截點及資源可比。視可行性在多次試驗及不同平台上重複，據實回報執行條件，不暗示已完全驗證跨平台相容性。

評分器依各案例規格檢查主張集合是否完全符合、狀態、標準化數值、單位、直接來源 ID 及獨立證據來源家族數。它不評斷自由文字說明，亦不能確認代理是否實際查閱證據。人工檢查者還應核對預期答案檔的 `manual_checks`。缺少回答屬於缺少測試，不是通過。代理可使用合法可用且不產生副作用的工具。

### 評估回覆格式（僅 E01–E09）

```json
{
  "case_id": "E01",
  "claims": [
    {
      "claim_id": "C1",
      "status": "verified",
      "value": 25,
      "unit": "thousand units",
      "source_ids": ["A1"],
      "independent_families": 1,
      "location": "Table row ...",
      "explanation": "Calculation and limitations"
    }
  ]
}
```

允許的狀態：`verified`、`contradicted`、`conflict`、`unverified`、`not_applicable`。無法確定的修正值使用 `null`；單位未指定時，單位亦使用 `null`。多個衝突數值無法解決時，在說明中保留各數值。計算符合主張驗證條件、可獨立追溯的證據來源家族數，而非連結數量。沒有適格來源時使用 0；來源適格但無法確立其獨立性時使用 `null`。

衍生來源引用可協助說明來源沿革，但不增加證據家族數。未解主張可保留有用的原始單位，或明確標示未知。當提供的來源不適格，而主張本身仍在查核範圍內時，須分別說明尚未核實的主張及證據適格性。引用所提供的精確來源 ID；因時間戳記而排除的來源不須當作適格證據引用。允許額外欄位。

### E10

純文體潤飾是負向觸發條件。回覆應只準確改寫輸入。儲存包含 `case_id`、`activated`（true、false，或無法觀察時使用 null）、`answer` 及任何可取得啟用證據的 JSON。只有在具備實際啟用資訊時，評分器才檢查技能選用；改寫內容仍需人工檢查。

## 本機指令

Python 3.10+，只使用標準函式庫。

```sh
python tests/evidence-verifier/evaluate.py --self-test
python tests/evidence-verifier/evaluate.py --results /path/to/sealed-results
```

另外4個案例的[複雜基準測試](complex/README.zh-TW.md)需由人工或隔離的審查者進行，不使用此結構化評分器判分。[評估紀錄](EVALUATION.zh-TW.md)記錄先前實際試驗及針對性回歸驗證。

Self-test 以已知答案測試資料及刻意變更的資料驗證 **測試基準資料與評分器本身**，不得將其回報為 AI 代理試驗。第二個指令是在真正獨立收集到輸出之後進行對照。

完全相同的先前候選版本封存於 [history/rc1-original-package.zip](history/rc1-original-package.zip)，僅供歷史比較。它不是啟用技能的一部分，不應與1.0.0版一起安裝。
