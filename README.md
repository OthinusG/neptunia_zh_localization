# 《超次元游戏 海王星》初代简体中文汉化

目标版本为 PS3 日版《超次元ゲイム ネプテューヌ》（BLJM60247）。工程覆盖本体、01.01／01.02 补丁增量及已提取的 DLC 标签。当前已建立语料基线和汉化工作流，译文从空表开始。

## 项目语料

仓库根目录收录以下三份原始提取文件。请保持基线文件字节不变。

| 文件 | 条目 | 用途 |
| --- | ---: | --- |
| `all_text.json` | 13,999 | 权威日文基线，含文本池、事件与效果脚本、EBOOT 和 DLC 标签 |
| `excluded_non_display.json` | 1,626 | 调试文本、窗口控制及内部键归档 |
| `patch_01.02_text_pool_full.json` | 7,106 | 01.02 完整文本池，用于回填对照，711 条增量已计入基线 |

## 汉化工作流

1. 从[工程计划](neptunia_localization_project_plan.md)选取任务，按一基条目范围在 JSON 中查看日文和场景上下文。
2. 将译文填入 [`tsv/translations.tsv`](tsv/translations.tsv)，采用 UTF-8 TSV，列为 `stable_id` 和 `zh`。按基线顺序录入非空译文。术语表的初始译名均为待确认稿。含实际换行、Tab 或引号时，使用标准 CSV 的双引号规则，以 Tab 为分隔符。字面量 `\n` 原样录入。
3. 更新[术语表](analysis/neptunia_glossary.json)，运行结构校验和质量提示扫描，逐条检查语义、人设、行业梗和 UI 文案。
4. 在[修改索引](neptunia_modification_index.md)记录批次范围、译文数及原样保留项，勾选计划，并与译文一起提交。

```sh
python3 scripts/verify_alignment.py
python3 scripts/scan_issues.py
python3 scripts/verify_alignment.py --export
```

校验要求基线与项目记录的 SHA-256 一致，并检查译文 ID、次序和控制标记。导出生成本地 `all_text_cn.json`，仅填充译文对应的 `zh`，保留全部条目及其顺序。未录入的 `zh` 为空。导出 JSON 供后续回填研究使用。控制符校验完成后，仍需在游戏中验证编码、字体、界面布局和演出。
