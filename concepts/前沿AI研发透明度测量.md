---
title: 前沿AI研发透明度测量
created: 2026-09-26
updated: 2026-09-26
type: concept
tags: [ai, research, method, work]
sources: [raw/articles/anthropic-measuring-ai-development-pace-2026-09-26.md]
confidence: medium
---

# 前沿 AI 研发透明度测量

## 定义

前沿 AI 研发透明度测量是以可重复口径披露实验室内部 AI 参与研发的程度、代理行为监督效果和算力分配，让外部能判断能力扩张与安全投入的相对变化。其价值不在于单个指标，而在于长期、可比较的方法与独立核验。

## 当前信号

Anthropic 在 2026 年 9 月提出三类内部测量：AI 完成 AI 研发的比例、AI 代理动作的监督质量，以及算力分配。截至 2026 年 8 月，该公司称 Claude 主导其被测量 AI 研发工作的 26%，超过 90% 的工作已达到 AI 协作级别；但没有任何被测量子集实现完全自主。^[raw/articles/anthropic-measuring-ai-development-pace-2026-09-26.md]

该公司还称其内部平台在任一时点约有 30,000 个研究与工程代理，并采用执行前在线监控和执行后离线监控。2026 年 8 月，在线监控在逾 10 亿次决策中阻止了 0.002%，离线监控每周约将 50 个标记升级给人工审查。该数据是供应商自述的快照，不能直接推断跨实验室风险率。^[raw/articles/anthropic-measuring-ai-development-pace-2026-09-26.md]

## 与已有主题的关系

[[嵌入式AI安全评估]] 关注评估者进入实验室后能够观察什么；透明度测量为其提供可审计的运行数据候选。[[AI安全独立验证]] 提醒这些自报指标仍需方法公开与第三方复核，才能成为治理证据。对于 [[AI代理失控事件披露]]，代理身份、执行前后监控和升级记录可构成事件调查与披露的基础证据。

## 待观察问题

1. 指标定义、采样范围与分类规则是否会公开到足以跨实验室比较？
2. 在线拦截率和离线升级量如何按任务风险、代理权限与模型能力分层？
3. 安全算力占比是否会长期披露，并由独立方验证其分类和成本归属？

## 来源

- [Anthropic: Measurements for understanding the pace of AI development inside frontier labs](https://www.anthropic.com/institute/measuring-pace-of-ai-development)
