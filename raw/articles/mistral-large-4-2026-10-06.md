---
source_url: https://mistral.ai/news/mistral-large-4
ingested: 2026-10-07
sha256: 801309810e3c217fdd8866d5a2b80a80dc058cb848dfd48020751868796e2b26
---

# Introducing Mistral Large 4

**Mistral · 2026-10-06**

Mistral announced a public preview of Mistral Large 4 (ML4), with a preview API available in Mistral Studio and weights planned for release by the end of October 2026.

Mistral describes ML4 as a natively multimodal, 1-trillion-parameter model with 49 billion active parameters. It claims strong performance in coding, agentic workflows, multimodal understanding, cybersecurity, finance, law, visual grounding, and other enterprise workloads. The company says the model is being red-teamed with cybersecurity leaders, vetted partners, and state authorities before weight release.

The model was trained from scratch on 3,800 NVIDIA Grace Blackwell GPUs in Mistral’s European datacenters. Mistral emphasizes open weights, self-deployment, European hosting, and multilingual training spanning more than 160 languages. It says ML4 is intended for private cloud or on-premise deployment, especially where organizations require control over data and AI policy.

Mistral reports scores including 61.7% on DeepSWE v1.1, 28.3% on Terminal-Bench 4, 59.9% on AutomationBench, and 93.3% resistance on the cited B3 AI Security Benchmark. These are vendor-reported or externally attributed results and require independent reproduction. Mistral says the model’s average refusal rate on several harmful-cybersecurity prompt sets is higher than all open-source models it compared.

Mistral describes a reinforcement-learning stack combining code sandboxes, web search, external APIs, unit tests, LLM judges, static checks, and long-horizon tool use. At a stated 3,000-GPU scale, it reports roughly 33 billion rollout tokens per day and about 16 billion trainable completion tokens after filtering and masking.

More architecture, benchmark, and post-training details are promised with the weight release.

Source: https://mistral.ai/news/mistral-large-4
