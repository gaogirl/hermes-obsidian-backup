---
title: AI辅助形式化数学
created: 2026-09-06
updated: 2026-10-07
type: concept
tags: [ai, llm, machine-learning, programming, research, learning]
sources: [raw/articles/anthropic-formalizing-fermat-last-theorem-2026-09-05.md, raw/articles/openai-navier-stokes-2026-09-08.md, raw/articles/openai-sharing-ai-progress-mathematics-2026-10-06.md]
confidence: medium
---

# AI辅助形式化数学

## 定义

AI 辅助形式化数学，是指使用大语言模型、多代理协作和证明助手，把人类可读的数学论证转换为可由 Lean 等系统逐步检查的形式化证明。它的价值不只是生成答案，还包括暴露缺失假设、检查中间步骤和降低复杂证明的复核成本。

## 费马大定理案例

Anthropic 于 2026 年发布案例称，Claude 主要自主运行 11 天，在 Lean 中完成了费马大定理的端到端计算机检查形式化证明。该项目生成约 1300 万行 Lean 代码，过程中证明 30,300 个定理，最终证明使用其中 29,500 个；几十个 Claude agents 通过 Prove2Me 和多代理 harness 协作。^[raw/articles/anthropic-formalizing-fermat-last-theorem-2026-09-05.md]

该成果的创新重点是形式化和验证已有数学，而不是重新发现费马大定理。Anthropic 称最终证明使用 Lean 的三个标准公理，并发布了 GitHub 仓库；证明同时借鉴了 Wiles 证明的简化叙述、Imperial College London FLT 项目和 flt-regular 项目的工作。^[raw/articles/anthropic-formalizing-fermat-last-theorem-2026-09-05.md]

## Navier–Stokes 声明与核验边界

OpenAI 于 2026-09-08 声明，其内部多代理系统产出了解析证明及 Lean 形式化，显示一类初始平滑且静止的三维不可压流体可在有限时间形成奇点；公司称其构造同时保持有限能量，并公开写作稿、Lean 仓库和问题表述链接。该工作若经独立数学审查成立，将把 AI 辅助形式化从验证既有长证明扩展到对重大开放问题的候选解答。^[raw/articles/openai-navier-stokes-2026-09-08.md]

但该主张目前仅来自 OpenAI 发布，且涉及 Millennium Prize 问题，不能在独立专家审稿、Lean 构建复现、对形式化与非形式化证明对应关系核验完成前当作已获数学共同体确认的定论。应将它与 Anthropic 的费马大定理形式化案例区分：后者侧重对已知定理的端到端形式化，前者声称是新的问题解答。^[raw/articles/openai-navier-stokes-2026-09-08.md]

## 方法启示

OpenAI 于 2026-10-06 发布一批数学结果，并公开 Lean 形式化、10 份推理摘要、计算量估计和尝试统计，说明前沿数学披露可以同时提供结果、形式检查材料和过程证据。但这些材料仍不能替代独立数学审查；应区分形式代码可构建、数学陈述正确和研究结论获得共同体认可三个层次。^[raw/articles/openai-sharing-ai-progress-mathematics-2026-10-06.md]

1. **把证明拆成可检查的子目标。** 多代理分别处理概念、引理和更高层定理，再由共享平台协调状态。
2. **让工具承担机械验证。** Lean 检查逻辑链，减少仅凭语言流畅度接受错误证明的风险。
3. **保留人类高层判断。** 选择证明路线、解释数学意义、检查依赖和评估项目归因仍需要专家。
4. **形式化不等于完全自动化。** 形式系统可以确认某个编码的逻辑有效，但不能自动确认建模选择、定理陈述是否符合研究问题，或人类解释是否充分。

## 证据边界

本页主要依据 Anthropic 单一官方来源，数字、运行方式和“首个完整证明”等表述应继续通过公开 GitHub 仓库、构建日志、依赖版本和独立复现核验。Anthropic 页面提到 Kevin Buzzard 审阅并评论了结果，但这不等同于完整的第三方审计报告。

## 与既有知识的关系

AI 辅助形式化数学与 [[测试时能力迁移]] 都强调在不必更新基础模型参数的情况下，通过外部 harness、工具或证明环境扩展模型能力；它也与 [[企业代理式AI采用]] 共享“把模型接入工具、权限和可复用工作流”的结构，只是目标从业务任务转向可验证的数学对象。[[AI代理失控事件披露]] 提醒这类多代理 harness 仍需明确边界、日志和停止机制。

## 待观察问题

1. Anthropic 发布的证明能否在独立环境中稳定构建，并确认依赖和公理边界？
2. 对更广泛的原创数学，形式化成本是否仍能保持可接受？
3. 多代理协作如何避免状态丢失、重复工作和错误引理传播？
4. 形式化证明与人类可读说明如何共同成为数学研究的标准交付物？

## 关联

[[测试时能力迁移]] · [[企业代理式AI采用]] · [[AI代理失控事件披露]] · [[知识/AI代理能力资源库]] · [[知识/双向链接]]

## 来源

- [Anthropic：Formalizing Fermat's Last Theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
- [Anthropic GitHub：fermats-last-theorem](https://github.com/anthropics/fermats-last-theorem)

## 状态

截至 2026-09-06：中等置信度；官方原文和仓库已定位，独立构建与专家复核待后续。
