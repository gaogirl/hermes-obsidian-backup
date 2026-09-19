---
source_url: https://www.anthropic.com/research/formalizing-fermats-last-theorem
ingested: 2026-09-06
sha256: 3a522fffe5b2ee4f44721aea8ac0a035a04a65ff6167abdfafd41d96892de40a
---

# Formalizing Fermat's Last Theorem

Anthropic 表示，Claude 在 11 天内、主要以自主方式，用 Lean 编程语言完成了费马大定理的端到端计算机检查形式化证明。Anthropic 将其称为首个完整的、经过计算机检查的费马大定理证明。

费马大定理断言：当 n > 2 时，正整数 a、b、c 不满足 aⁿ + bⁿ = cⁿ。Andrew Wiles 于 1995 年发表了人类数学证明。此次工作的创新重点不是重新发现数学定理，而是把既有数学推理改写成证明助手可以逐步检查的形式。

## 工作规模与方法

Anthropic 称，Claude 生成了约 1300 万行 Lean 代码，并在过程中证明了 30,300 个定理，其中 29,500 个被最终证明使用。几十个 Claude agents 协作定义概念、证明中间定理并推进更困难的陈述。项目使用 Prove2Me 协作平台和基于 Claude Code 的多代理 harness，消耗约 60 亿输出 token。

成品证明由 Lean 检查，仅使用 Lean 的三个标准公理；Anthropic 将完整证明发布到 GitHub。证明基于 Darmon、Diamond 和 Taylor 对 Wiles 证明的简化版本，并复用了 Imperial College London FLT 项目与 flt-regular 项目的部分成果。Anthropic 研究者表示，人类输入主要限于高层次优先级指示。

## 证据边界

这是 Anthropic 对其内部运行和成果的公告；页面提供了 GitHub 证明、相关项目链接和 Kevin Buzzard 的评论，但本文不替代对仓库构建日志、依赖版本和独立复现的检查。形式化证明降低了逻辑检查负担，但不意味着人类可读的解释、数学建模选择和项目归因不再需要审查。

原始链接：[Anthropic 原文](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
完整证明：[GitHub](https://github.com/anthropics/fermats-last-theorem)
