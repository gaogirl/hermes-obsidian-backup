---
title: AI代理专业工作训练
created: 2026-10-07
updated: 2026-10-07
type: concept
tags: [ai, llm, inference, automation, work, research]
sources: [raw/articles/openai-ironclad-computer-use-2026-10-06.md, raw/articles/openai-atlassian-partnership-2026-10-06.md]
confidence: medium
---

# AI代理专业工作训练

## 定义

AI 代理专业工作训练，是把真实业务中的规则、工具、例外和验收标准转化为可训练、可评估的长流程任务，使模型不只完成单步操作，还能交付可验证的最终状态。

## 2026-10-06 的证据

OpenAI 与 Ironclad 将法律、商业和采购工作拆为 11 个任务，每项按 8–50 个标准评估，并使用托管软件环境、合成任务和强化学习训练代理。OpenAI 报告 GPT-6 Astra 在该研究评测上的平均得分为 55.0%，GPT-5.6 Sol 为 41.6%；平均尝试时间为 19.2 分钟与 37.0 分钟。时间是基于假设处理速度的模拟估计，不是客户实际节省时间。^[raw/articles/openai-ironclad-computer-use-2026-10-06.md]

Atlassian 与 OpenAI 则把企业知识图谱、项目文档和权限上下文接入 Rovo、ChatGPT 和 Codex，并探索让团队分派代理任务、跟踪进度、记录决策和复核结果。^[raw/articles/openai-atlassian-partnership-2026-10-06.md]

## 方法要点

- 让领域专家定义任务和成功标准，而不是只用通用 benchmark。
- 把业务规则、权限和例外作为任务状态的一部分。
- 使用细粒度 rubric、测试环境和最终状态检查，避免“步骤看似正确但结果不符合要求”。
- 对真实客户数据、隐私、权限和模拟环境边界做隔离。
- 保留人工复核；供应商自报的研究成绩不等于生产可靠性。

## 关联与待验证

该方法连接 [[企业代理式AI采用]]、[[GPT-6家族使用与代理工作流指南]]、[[AI代理运行时安全]] 和 [[知识/双向链接]]。后续需要独立复现实验结果，并验证从合成任务迁移到真实企业工作流时的性能、成本和错误率。
