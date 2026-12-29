# Preview examples and validation
[English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

All input files are synthetic. In a new file-capable AI chat, upload [SKILL.md](../../../skills/evidence-verifier/SKILL.md) and only the contents of one example's input directory. Ask: **Please check whether the numbers in this report match the original source data.** Do not upload the sample output or expected answers. Review the result and independently locate evidence in the original files. No special output format is needed.

| Example | Input | Observed output (Traditional Chinese) |
|---|---|---|
| Beginner: Excel mismatch | [files](examples/beginner/input/) | [actual response](examples/beginner/sample-output.md) |
| Advanced: PDF, Excel, CSV and conflicting sources | [files](examples/advanced/input/) | [actual response](examples/advanced/sample-output.md) |
| As-of: preliminary vs final | [files](examples/cutoff/input/) | [actual response](examples/cutoff/sample-output.md) |

The [English](examples/beginner/sample-output.en.md) and [Japanese](examples/beginner/sample-output.ja.md) explanations are translations of the actual beginner response, not separate agent trials. Results may vary. See [candidate validation](EVALUATION.md) for observed failures, limits and methods. If you try it, please tell us what was easy, inconvenient, incorrect or missing in [Issues](https://github.com/duolccloud/personal-ai-skills/issues). No confidential attachments.
