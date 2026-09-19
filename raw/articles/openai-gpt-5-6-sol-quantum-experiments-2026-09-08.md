---
source_url: https://openai.com/index/codex-quantum-computing-experiments
ingested: 2026-09-09
sha256: ef760f73931802078f2c96befda11e5a0ccc74095eacefbc3438e74b3acad318
---

# How GPT-5.6 Sol helps run quantum computing experiments

> 抓取时间：2026-09-09。本文件保存 OpenAI 于 2026-09-08 发布页面的可提取正文；页面中的实验图表保留为原网页内容，未下载。

OpenAI 报道，MIT Engineering Quantum Systems Group 的研究生 Beatriz Yankelevich 将 GPT-5.6 Sol 通过 Codex 接入实验室软件，用于运行和改进量子芯片的常规测量。该组研究超导量子比特；芯片制造、封装、冷却后，研究人员通过软件与硬件交互。OpenAI 将这种由重复测量、软件控制和适应性决策构成的校准工作视为 AI 代理的试验场景。

Yankelevich 在一块未校准的六量子比特标准芯片上测试系统。她向 Codex 提供测量专用 skills，说明如何运行和评估每种实验；系统据称结合芯片设计目标选择测量参数、操作硬件、分析数据，再决定精调测量或保存结果供下一步使用。

文章称，在信号清晰时，Codex 几乎不需人工干预即可完成标准测量序列：找出量子比特跃迁频率，校准控制与读出脉冲，并确定量子信息保持时间。信号弱或噪声大时，GPT-5.6 Sol 寻找适合参数需要更久，且有时需要有经验的研究人员指导。作者将此解读为：当前代理可处理定义清楚的实验工作流，但对模糊物理结果的解释仍有局限。

EQuS 据称已定期用代理处理常规测量，以让研究人员转向结果分析、实验设计和后续规划。对于新颖实验，Yankelevich 给 Codex 更窄的目标，并利用其编写、修改和测试控制、分析与模拟代码的能力；但文章同时指出，资深研究人员有时仍能更快确定最佳校准设置。

## 原文关键链接

- [OpenAI 页面](https://openai.com/index/codex-quantum-computing-experiments)
