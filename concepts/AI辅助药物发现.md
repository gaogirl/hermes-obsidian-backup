---
title: AI辅助药物发现
created: 2026-09-05
updated: 2026-09-28
type: concept
tags: [ai, machine-learning, research, health]
sources: [raw/articles/google-gelomics-ai-drug-discovery-2026-09-04.md, raw/articles/reuters-roche-autonomous-ai-labs-2026-09-28.md]
confidence: low
---

# AI辅助药物发现

## 定义

AI 辅助药物发现是把机器学习、细胞/组织实验和分子空间数据结合起来，用于优化实验条件、预测药物反应和改进临床试验设计的工作流。它不是单独由模型替代实验，而是将模型预测嵌入可重复的生物实验与临床验证链条。

## 2026-09-04 的案例信号

Google Australia 报道，Gelomics 将三维人体组织模型、逐细胞分子图谱与 Google Cloud 的 Gemini Enterprise Agent Platform 结合：一方面预测并优化组织培养条件，另一方面训练模型把肿瘤分子图谱与实验药物反应和临床结果联系起来。公告称，其目标是据分子图谱预测药物疗效，并进一步帮助筛选更适合临床试验的患者群体。^[raw/articles/google-gelomics-ai-drug-discovery-2026-09-04.md]

## Roche 案例信号

Reuters 报道，Roche 表示已开始建设 autonomous AI-driven labs，以加速药物研发发现；公司称 2026 年前两个季度末回溯的研发管线决策中，40% 有可追踪的 AI 或计算贡献，Target Nexus 计划在 2026 年底参与 80% 的研究组合决策。这里的比例和研发成功率是公司在投资者日披露的指标，不能直接等同于 AI 的因果增益。^[raw/articles/reuters-roche-autonomous-ai-labs-2026-09-28.md]

该案例把本页已有的“模型预测嵌入实验验证链条”扩展为更完整的闭环：实验执行、数据分析、组合决策与资源配置可能逐步连接，但自主程度、人工审批和可复现性仍需技术材料核验。


当前材料只有合作方官方案例，且平台原型目标时间为 2027 年年中；个体患者治疗用途仍需临床验证。因此本页使用 `confidence: low`。尚不能据此证明模型在真实临床环境中提高疗效、降低成本或减少动物实验。

## 关联

- [[知识/企业代理式AI采用]]：企业代理平台进入专业工作流时，需要关注权限、审计和人工复核。
- [[concepts/代理原生视频表示]]：两者都体现了把非文本数据组织成可供 AI 系统查询和推理的结构化表示。
- [[concepts/AI安全独立验证]]：生物医学预测需要独立验证和风险治理，而不能只依赖供应商案例。
