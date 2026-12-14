# 位置权重消融

目标：比较 `none / uniform / tail7 / tail7_exp / linear` 五组，确定窗口位置权重的实际预测收益。

## 已实现

- 对真实 Aurora 模型接入逐样本权重，先计算每个样本的重构 MSE 和预测 MSE，再取 `mean(weight * loss)`。
- 权重经过 dataset/collator/model；原训练入口需显式设置 `AURORA_WEIGHTED_LOSS=1`。本目录独立入口直接提供权重。
- 原模型未提供 `robust_weight` 时保持原损失；加权实验全部关闭 flow loss，使用实际接受训练的 linear head 预测。
- 三个外部源文件修改前备份到 `source_backup/`，哈希与原路径见 `integration_manifest.json`。
- `test_ablation.py` 检查逐样本梯度、未触发原异常阈值时全 1 权重等价性、原评分函数一致性、趋势导数尺度、训练集阈值、日期隔离等。触发阈值时，新的可加权分支按样本分别计算有效元素均值，五组均使用这个相同分支。

## 固定协议

原始观测来自 `D:/PyCharmPojects/Agno_prediction/teamB/outputs/run_teamB_jiaozuo_20260228_184032/processed/y_wide.parquet`。

- 为保持三个行业的评分通道和评估日历一致，取三行业共同业务时段 2023-07-01 至 2025-10-11，保留历史和标签均无缺失的共同窗口。
- 历史窗口 30 天、预测窗口 7 天。按原日历 70% / 15% / 15% 划分，去掉跨边界的预测标签。
- 训练截止 2025-02-02，验证截止 2025-06-07，之后为测试。训练/验证/测试窗口数为 470/119/120。
- 标准化参数仅用训练期；每个历史窗口独立拟合参考趋势；阈值只用训练窗口分数的 0.9 分位数。
- 参考趋势保留原实现的 L1 拟合、L1 导数变化惩罚、alpha2=0.3、x=arange(K)/10、scale_free=True。使用 SciPy HiGHS 求解等价线性规划。不同 LP 最优解存在多解可能，本实验中所有组共享同一残差缓存。
- 异常评分仍汇总三个行业。只改变位置向量；样本映射固定为原 soft 比例降权。
- 位置向量不归一化，与源代码一致。每种方案分别按相同训练分位数校准阈值，常数缩放理论上抵消（除 1e-12 数值项）。
- 相同初始化种子、批次顺序、训练预算、预测日期；不按权重删除测试样本；文本不包含 robust_weight。
- 原代码使用重构+预测 MSE，并非稿件的单独预测 MAE。为隔离权重效应，本实验保留现有 MSE，不同时更改损失类型。
- AdamW，lr=2e-5，batch=8，30 epochs，seeds=5252/5253/5254。按未加权验证集首日 MAE 选择 checkpoint。
- 主指标为首日原单位 MAE，辅助报告 RMSE、MAPE，以及七步合并指标；MAPE 排除绝对值不超过 1e-8 的真实值并记录数量。
- 原配置从头初始化，包括原代码中冻结的随机初始化 BERT/ViT；这不是使用预训练语言/图像权重的实验，也不复用可能见过测试期的旧检查点。

## 数据边界

本机云图文件日期从 2025-11 月开始，与负荷数据结束日期不重叠，所以本实验云图为相同白图占位；仅 10 个窗口匹配历史气象记录。它是现有可用数据上的位置权重控制实验，不能当作完整多模态系统的验证。

因消除了原代码整段趋势拟合/整段标准化，以及改用无泄漏共同时间划分，不能把新指标直接与旧论文表格相减来声明收益。

## 运行

在 `C:/Users/A/Desktop/Applied_Energy` 执行：

```powershell
python weight_ablation/install_hooks.py
python weight_ablation/run.py prepare
python weight_ablation/test_ablation.py
python weight_ablation/run.py run --output weight_ablation/results
python weight_ablation/run.py summarize --output weight_ablation/results
python weight_ablation/analyze_results.py weight_ablation/results
```

正式实验共 5 组 × 3 行业 × 3 种子 = 45 次训练。已完成且配置哈希一致的任务会跳过。中断在某个任务内部时该任务重头运行；不存在隐式恢复优化器状态。

先行 pilot 使用农业、单种子、3 epochs，旨在检查训练与评估稳定性，不能据此认定最优方案。`smoke/` 中只训练两个 batch 的结果仅是接口测试，不作为效果证据。

每个任务产生 `history.csv`、`status.json`、`best_trainable.pt`、`test_predictions.csv`、`result.json`。`run_manifest.json` 固定代码/数据哈希。最佳权重文件保存训练参数和缓冲区，恢复完整模型需使用相同源码、配置和种子重建冻结模块。

尚未完成的任务没有指标，不填入推测数字。正式结果齐全后，先将每组验证 MAE 除以同一行业、同一种子的无权重对照 MAE，再对行业和种子宏平均，按该值确定候选；报告三个行业全部测试结果和种子离散程度。`analyze_results.py` 会逐行验证各组测试预测日期与步长一致，任务不齐全时不输出排名。
