---
source_url: https://openai.com/index/navier-stokes-solution
ingested: 2026-09-09
sha256: 8fdd26fca99ec1ebef998a2dbeca1bec1da9d9f4f78da0f45214766fe408f8d6
---

# On the Navier–Stokes Millennium Prize Problem

> 抓取时间：2026-09-09。本文件保存 OpenAI 于 2026-09-08 发布页面的可提取正文；页面内的图像与外链资源保留为链接，未下载。

OpenAI 表示，其内部系统产出了一份关于 Navier–Stokes existence and smoothness 问题的解答：初始静止且光滑的三维不可压流体可在有限时间形成奇点。该公司同时公开了证明写作稿和 Lean 形式化版本，并称结果建立 Clay Millennium Prize 问题表述中的 C（及 D）项。

页面解释，Navier–Stokes 方程描述连续介质的流动；核心开放问题是平滑三维不可压流体会否在黏性作用下形成有限时间、速度无界的奇点。OpenAI 所述构造是向内螺旋并沿轴向拉伸的涡旋：中心区缩小且加速，同时保持有限能量；外力保持平滑，方程中的加速度、压力梯度、动量传递和黏性项须发生精确抵消。

OpenAI 称该工作使用了一个能力高于 GPT-6 Astra、仍在训练中的内部模型，并以协调式多代理系统探索问题。代理可访问缓存互联网和代码运行工具；产生 Navier–Stokes 结果的组约有 10,000 个并发代理。自 9 月 1 日启动后，系统于 9 月 5 日（约 88 小时后）得到解答，随后使用 GPT-6 Astra 花 17 小时进行 Lean 形式化和验证。该公司称所有尝试共发送 490 万条消息、使用约 3000 亿输出 token；Navier–Stokes 部分为 270 万条消息、约 1300 亿输出 token。

页面还称，系统曾解决无外力 Euler 正则性问题的一个版本；OpenAI 在完成完整项目与 Lean 验证后，联系了 Levent Alpöge 与 Tristan Buckmaster。后者的工作据称是受迫 Euler 问题而非同一 Navier–Stokes 结论。OpenAI 表示不打算申领 Millennium Prize，并将该发布定位为模型能力进展的报告。

## 原文关键链接

- [OpenAI 页面](https://openai.com/index/navier-stokes-solution)
- [官方问题表述（Clay Mathematics Institute）](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf)
- [OpenAI 的 Lean 形式化仓库](https://github.com/openai/NavierStokesAndEuler)
- [OpenAI PDF 写作稿](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf)
