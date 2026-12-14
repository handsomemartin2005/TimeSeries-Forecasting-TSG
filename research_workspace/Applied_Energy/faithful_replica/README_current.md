# 当前清晰版

当前主文件：`RMPF-Orion_TCRG_revised.drawio`。

- TCRG 已按当前正文重绘为：观测序列→参考趋势→窗口异常评分→样本权重→加权训练损失。
- 趋势正则为 D^(2)，训练损失为 (1/N)Σω_n|ŷ_n−y_n|。原始窗口直接输入编码器，趋势不替代输入。
- `RMPF-Orion_clean_native.drawio` 与 `RMPF-Orion_faithful.drawio` 同步最新内容。
- 当前生成脚本为 `revise_tcrg.py`；`clean_figure.py` 记录上一轮清晰化处理。

- `RMPF-Orion_faithful.drawio` 已同步为相同内容，兼容之前的文件链接。
- 七处立体方块全部是原生组合图形，包含原型库的两处方块。
- 曲线、散点、异常点均为原生对象；天气及文档图标为清晰SVG。
- 仅两张云照片为高分辨率位图。来源与许可见 `assets/clean/credits.md`。
- 图中原始截图小资产均已移除，没有整图底图覆盖。
- 本次修改前的文件保存在 `audit/before_clear_revision.drawio`。
- `clean_figure.py` 从该备份生成本次清晰版；早期的 `build_faithful.py` 用于原图复刻基线，不应把它的输出误认为当前清晰版。
