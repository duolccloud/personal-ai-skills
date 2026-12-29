# プレビュー版の例題と検証
[English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

すべて架空のデータです。ファイル添付に対応した新しい AI チャットに、[SKILL.md](../../../skills/evidence-verifier/SKILL.md) といずれかの例題の input フォルダ内のファイルのみを添付し、「このレポートの数値が元資料と一致しているか確認してください。」と依頼します。サンプル出力や正解は添付しません。重要な数値は元資料から再確認してください。

| 例題 | 入力 | 実際の出力（繁体字中国語） |
|---|---|---|
| 入門：Excel の数値不一致 | [ファイル](examples/beginner/input/) | [出力](examples/beginner/sample-output.md) |
| 応用：PDF、Excel、CSV、資料の矛盾 | [ファイル](examples/advanced/input/) | [出力](examples/advanced/sample-output.md) |
| 時点：暫定値と最終値 | [ファイル](examples/cutoff/input/) | [出力](examples/cutoff/sample-output.md) |

入門出力の[英語訳](examples/beginner/sample-output.en.md)・[日本語訳](examples/beginner/sample-output.ja.md)は独立した試験ではありません。結果は環境や実行によって異なります。[検証結果と既知の制約](EVALUATION.ja.md)を参照してください。実際の使い勝手、不便な点や誤りは [Issues](https://github.com/duolccloud/personal-ai-skills/issues) にお寄せください。機密資料は添付しないでください。
