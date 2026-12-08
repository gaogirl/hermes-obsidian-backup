---
source_url: https://openai.com/index/asana-browser-agent
ingested: 2026-10-10
sha256: e5513019ba90a337c5cdb41361f8139e4f68e44607722d6609b2bea898752256
---

# Asana cuts model costs 76x in browser tests with GPT-6.1 Sol

> 来源：OpenAI，2026-10-09。以下为网页抓取的 Markdown 原文要点与正文。

Using GPT-6 Astra in Codex, Asana made its browser agent 76x cheaper and 5x faster in tests.

- 76x lower estimated model costs with the optimized workflow
- 5x faster browser runs
- average estimated model cost: $0.47 per run

Asana’s StackAI platform lets customers build workflows that navigate websites, fill forms and gather information. StackAI CTO Frank Hidalgo used GPT-6 Astra in Codex to map the codebase, investigate the browser agent and run experiments. Work estimated at one to two months by hand took about a week.

Asana’s 144-run study tested GPT-6.1 Sol and three other frontier models. The optimized workflow on GPT-6.1 Sol averaged $0.47 in estimated model costs and about four minutes per run, compared with the original production setup on Model B.

GPT-6 Astra found that fixed instructions and tool definitions were cached, but the growing history of page text and screenshots was not. The agent also dropped older screenshots and trimmed text at nearly every step, which altered the history and could force revisits.

The team tested larger history budgets, caching policies and screenshot policies. The best-performing policy let screenshots accumulate to 20 before cutting back to the most recent one; combined with a larger history budget, this preserved earlier history longer. Every run in the optimized GPT-6.1 Sol workflow completed the task and returned the correct answer in the study.

On GPT-6.1 Sol, the changes reduced cost from $1.97 to $0.47 per run; 89% of input came from cache at 5% of the uncached price. The investigation also showed that the larger history budget increased successful answers from 3/18 to 18/18 in the reported tests.

The study and claims are OpenAI/Asana customer-case-study evidence, not an independent benchmark. The page notes that the full study is available on Asana and StackAI blogs.
