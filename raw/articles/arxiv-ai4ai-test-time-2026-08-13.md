---
source_url: https://arxiv.org/abs/2608.12307v1
ingested: 2026-08-13
sha256: 332264cb3ac2ace616f4ef026ab18450082c2b390b83779a0df55865bf9b8a90
---

# AI4AI at Test-Time: Strong-to-Weak Capability Transfer via Harnesses

作者：论文作者列表见 arXiv。提交时间：2026-08-12 17:53:18 UTC。

论文研究“强模型到弱模型”的测试时能力迁移：更强的 builder model 不更新目标模型参数，而是构建并迭代优化 inference-time harness，帮助较弱模型更可靠地完成任务。作者在四个 Theory-of-Mind 基准上使用 5% 数据作为验证集，多轮改进 harness；摘要报告目标模型平均表现从 0.49 接近翻倍至 0.91。分析认为收益主要来自把不稳定推理转移到确定性代码、基准特定路由和严格答案格式约束，而不是单纯鼓励更长推理或更多采样。摘要还称 builder 模型推理投入与 harness 质量单调相关，较弱目标模型获得的增益更大。

> 本文件保存 arXiv 摘要/API 可核验的原始材料；数值与方法边界仍应以论文全文为准。
