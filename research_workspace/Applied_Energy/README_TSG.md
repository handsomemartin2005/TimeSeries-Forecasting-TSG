# RMPF-Orion · IEEE Transactions on Smart Grid LaTeX 工作稿

更新日期：2026-11-15。

## 使用方式

- 主文件：`maintext.tex`；编译结果：`maintext.pdf`。
- 章节：`tsg_sections/`；文献数据库：`tsg_references.bib`。
- 使用 XeLaTeX + BibTeX。PowerShell 中运行 `./build_tsg.ps1`，或执行 `latexmk -xelatex maintext.tex`。
- 源码压缩包包含编译所需文件和三张可编辑方法图；Word 原件副本、旧工程备份与 QA 中间文件保留在完整工作目录中，不装入压缩包。
- 上传到 Overleaf 后，将主文件设置为 `maintext.tex`、编译器设置为 **XeLaTeX**。
- 为兼容当前中文稿，仅增加 `fontspec` / `xeCJK` 和 TeX Live 自带 Fandol 中文字体。版心、正文 10 pt、Letter 纸张和双栏结构由官方 `IEEEtran.cls` 控制，未缩改版心或正文来强行满足页限。

## 模板来源

已在 IEEE 官方模板选择器中逐级选择：Transactions, Journals and Letters → IEEE Transactions on Smart Grid → Original research and Brief → LaTeX，并下载原始 ZIP。

- 官方模板入口：https://ieee-pes.org/publications/authors-kit/templates-and-sample-of-pes-technical-papers/
- 官方下载选择页：https://template-selector.ieee.org/secure/templateSelector/downloadTemplate?publicationTypeId=1&titleId=67&articleId=3&fileId=273
- 本地原包：`templates/TSG_official/IEEE-Transactions-LaTeX2e-templates-and-instructions.zip`
- 实际采用的官方示例：`templates/TSG_official/bare_jrnl_new_sample4.tex`
- `IEEEtran.cls` 与该官方 ZIP 内的文件完全一致。
- 官方 ZIP 不含 BibTeX 样式；配套 `IEEEtran.bst` 来自 CTAN 的 IEEEtran 标准发行包，原包保存在 `templates/IEEEtran/`。

投稿规则核对页面：https://ieee-pes.org/publications/authors-kit/preparation-and-submission-of-transactions-papers/

核对时页面标注 **Part 2 last revised May 2026**：首次投稿最多 10 页；摘要 150–200 个英文单词、关键词不超过 10 个。当前 PDF 为 **14 页的中文内容迁移工作稿**，不是已经满足全部投稿条件的英文定稿。

## 内容与图片来源

正文以用户指定的 `RMPF-Orion_代理购电量预测_修订稿10.16日.docx` 为准。原文件的只读副本保存在 `sources/word/`，原 Word 本身未修改。文内中文论述与实验数字保留；表格命令残留和数学符号丢失已按现有公式源恢复为 LaTeX 排版。

全文含 13 条编号公式、9 张表、12 幅编号图和 42 条参考文献。9 张实验及附录图片直接提取自指定 Word。

三张方法图对应关系：

| 稿件位置 | 用户提供的源文件 | 使用的画布 |
| --- | --- | --- |
| 图 1：总体框架 | `RMPF-Orion_overall_framework_sliding-window.drawio` | 唯一画布 |
| 图 2：TCRG 窗口加权机理 | `RMPF-Orion_TCRG_detail.drawio` | 第 2 页“02 TCRG 机理展开（论文推荐）” |
| 图 3：完整网络结构 | `RMPF-Orion_TCRG_revised.drawio` | 唯一画布 |

可编辑源和导出的 PDF 均在 `figure/tsg_methods/`。三个 `.drawio` 副本与桌面指定源文件的 SHA-256 一致，没有修改其中的图形内容。第三份 detail 文件的简图也已保留为备用 PDF，但论文只使用其“论文推荐”机理图，避免重复。

旧 TCRG / PMCF 位图及 Word 中标有“待重绘”的 BERT、ViT 独立示意图，由以上三张方法图替换。BERT/ViT 正文和公式保留。新增两句图引导语，图号、表号、公式号和参考文献引用使用 LaTeX 原生编号。

## 原稿中尚待作者处理的事项

这些事项没有擅自扩写、改变实验结论或执行 Word 批注中的要求：

1. Word 含两个候选标题。本稿采用首个标题“RMPF-Orion：面向代理购电量预测的鲁棒多模态特征融合框架”；另一候选标题为“基于多模态特征耦合的多行业代理购电预测研究”。
2. 作者仍为 Word 中的“作者A、作者B、作者C”，需要补入真实作者、单位及通信信息。
3. 文献综述中的“Xx 一段话总起”属于原稿待补提示，未放入印刷正文；其位置和原文保存在迁移记录中。
4. Word 中连续两个“1.2.1 代理购电数据预处理模块”小标题均保留其文字，序号改为 IEEE 自动编号。其首段实际讨论多模态相关工作，标题是否调整留待作者确认。
5. Word 中的研究亮点保存在 `tsg_sections/highlights_not_in_manuscript.tex`，未作为 Elsevier 的独立 Highlights 插入 IEEE 主稿。
6. 原 Word 参考文献 [9]（Cao 等，Robust Deep Gaussian Process…）含 `XXXX--XXXX` 页码占位。仅去掉印刷中的占位页码，未捏造页码或进行整套文献核验。该条和其他来源信息不完整的条目仍需核实。
7. 保留原稿不同实验口径下的不同数值，包括整体结果、对比、消融和附录摘要，没有将不同结果强行统一；这里完成的是内容迁移和排版，不是科学一致性审稿。
8. 保留中文正文、中文实验图，以及完整结论和附录；英文转换、摘要长度和 10 页初投稿限制需要在定稿阶段处理。

## 保存与核对

- 原 Applied Energy 主文件、章节、文献库和当时 PDF：`backups/pre_tsg_20261115/`。
- 迁移清单、原稿批注留档和源内容处理记录：`tmp/tsg_source/migration_audit.json`。
- 结构、数值、字体嵌入和编译核对：`tmp/tsg_source/validation.json`。
- 三个方法图已经以原生 draw.io PDF 导出，正文图片、表格和公式已经进行页面渲染检查。

此文件用于工程说明；不会作为论文正文的一部分输出。
