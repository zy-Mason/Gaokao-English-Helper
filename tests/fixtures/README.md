# 测试样本（tests/fixtures）

`tests/integration/flows/test_model_chain.py` 用的真实模型产出，**未做人工改写**。

来源：2026-12-19 用 `deepseek-flash` 跑通 `src` 链路产出：三页词典扫描图 → `dsocr` → `aijsoner` → `ranker`（3 轮）→ `story_maker` → `translator`，另加两次刻意诱导的坏回复。样本里没有任何 Key、账号或个人信息。

| 文件 | 对应链路环节 | 说明 |
| --- | --- | --- |
| `ocr_text.txt` | `dsocr` | 第 228 页（Saturday）的真实 OCR 文本 |
| `model_replies/ocr_words.json` | `aijsoner` | 与 `ocr_text.txt` 同一页的拆词返回（80 条；旧提示词下模型把断行拆碎的原样，如 `tears run down` / `her cheeks`，已加规则要求合并） |
| `words_ocr.json` | `load_items` | 真实词条前 40 条，`score` 全为 `null` |
| `words_scored.json` | `load_items` | 同 40 条词条，分数取自真实打分结果 |
| `model_replies/rank_ok.json` | `ranker` | 25 条一组的真实打分返回（全部 `int` 分数） |
| `model_replies/translator_ok.json` | `translator` | 旧版只按英文去重（不带语境）时的真实返回：10 项。现在翻译要求带段落语境、12 处加粗各一项，这份样本保留用于验证新链路会判它条数不符并追问；重跑链路后请换成新提示词下的返回 |
| `story.md` | `story_maker` | 真实故事原文（12 处加粗、10 个不重复短语；`run` 出现 3 次分属 3 个段落） |
| `model_replies/rank_bad_fenced.txt` | 坏回复 A | 真实返回带中文解释和 ```` ```json ```` 围栏 |
| `model_replies/rank_bad_count.txt` | 坏回复 B | 真实只返回 10 条（期望 25 条） |

更新方式：重新跑一遍 `src` 链路后覆盖同名文件即可，**不要手工清理格式**，畸形的部分正是要回归的边界。
