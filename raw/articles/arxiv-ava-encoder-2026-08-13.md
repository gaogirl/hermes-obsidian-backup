---
source_url: https://arxiv.org/abs/2608.12313v1
ingested: 2026-08-13
sha256: 0d442a02e77d8d1859f7c688eb4b38154a824b823b9153eed0c4f3d7c51f90cb
---

# AVA-Encoder: Towards Agent-Native Video Representation Learning

作者：Chuyue Li 等。提交时间：2026-08-12 17:58:02 UTC。

Creative agents still lack an effective way to learn from high-quality human films. AVA-Encoder（Agentic Video Auto-Encoder）把视频转换为知识图谱表示，再重建回视频：层级节点和状态节点保存结构化文本，关联资产层保存生成的图像、音频和视频，类型化边保存文本与资产之间的关系，使代理能够查询和编辑。视频重建差异被转化为自然语言更新方向，用于外循环的策略伪训练以及可选的测试时知识图谱表示细化。论文摘要报告其相对最强外部基线提升 20.7 个百分点；在策略受控实验中，使用少 74.3% 的系统提示词 token，同时超过人工调优策略。作者声明发布完整框架、视频重建基准和高质量电影知识图谱表示数据集。

> 本文件保存 arXiv 摘要/API 可核验的原始材料；实验数字和“发布”状态仍应以论文全文与仓库为准。
