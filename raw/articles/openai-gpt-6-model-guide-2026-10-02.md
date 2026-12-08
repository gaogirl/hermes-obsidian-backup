---
source_url: https://openai.com/index/practical-guide-building-gpt-6/
ingested: 2026-10-04
sha256: 4dd033af818b745faf96445e59b4fd20b6a745776f66b749104c4095657b0e68
---

# A model guide for the GPT-6 family

**Published:** October 2, 2026

**Subtitle:** Practical tips for getting the best results from GPT-6 models while managing time and cost

GPT-6 is OpenAI's advanced suite of models, offering a choice of models for different kinds of work. The guide covers model selection, effective instructions, long-running work, and production readiness for prototypes, features, and multi-step workflows across code repositories, databases, and external APIs.

## TL;DR

- **Run effectively in production:** Use caching and compaction to manage context and cost. Measure task success and latency, and plan for monitoring and data controls.
- **Match the model to the workload:** Balance capability, cost, and latency by choosing the model, reasoning effort, and speed that fit the task.
- **Adjust prompts and skills:** Keep prompts, skills, and repository instructions consistent about what the model should deliver, what it can do independently, and what counts as done.
- **Keep long-running work on track:** Use steering, async tools, and delegation for updates and independent work. Set clear boundaries for when the model should ask for input.

## Production practices

The guide recommends removing context the task does not need while retaining relevant evidence, and running independent tasks together when the application supports it. It recommends prompt caching for recurring work, placing stable instructions and reference material before changing task details, and keeping tool definitions consistent. OpenAI states that cached input tokens can cost up to 95% less than uncached input tokens, depending on the model. It also recommends compaction for longer conversations, monitoring behavior, reviewing data controls, and testing representative tasks while measuring task success, latency, and cost per successful task.

## Model and reasoning selection

The guide describes the following workload mapping:

- **GPT-6 Astra:** hardest reasoning work where maximum intelligence is needed.
- **GPT-6.1 Sol:** complex coding, research, and computer use.
- **GPT-6 Luna:** focused tasks at scale and everyday repeated work with a clear goal, such as invoice-field extraction, request classification, or structured summaries.

It describes reasoning levels as low for routine extraction or small edits, medium for work requiring judgment, high for difficult debugging and deeper analysis, and extra high or max only when the improvement justifies additional time and cost. It also describes Fast mode for latency-sensitive API use and Ultrafast mode for premium rapid iterations, with the latter available for GPT-6 Astra according to the guide.

## Prompts, skills, and decision boundaries

The guide recommends starting with a clear assignment that specifies the desired result, audience, relevant context, constraints, and completion criteria. It recommends keeping skill descriptions short and explicit, loading supporting details only when needed, updating AGENTS.md with relevant documents and tests, explicitly authorizing safe routine workflows, setting decision boundaries for independent action versus approval, and defining what “done” includes, such as implementation, execution, inspection, and fixing failures.

## Long-running work

For API workflows, the guide recommends mid-turn steering, asynchronous tool calling, parallel work, and multi-agent delegation. Steering queues an update without cancelling running tools or undoing completed actions. Asynchronous tool calling allows independent work to continue while a slower task runs, while dependent work waits for its result. Multi-agent workflows can delegate independent subtasks and combine findings; the guide identifies this as beta.

For Codex workflows, the guide recommends answering clarification questions as work progresses and redirecting active tasks when requirements change. It also describes computer use for GPT-6 Astra, GPT-6.1 Sol, and GPT-6 Luna, while recommending APIs or connected tools when they are simpler and more reliable. Playwright is identified for browser control and PyAutoGUI for desktop applications.

## Evidence boundary

This is an official OpenAI implementation guide and therefore documents the vendor's recommendations and claims. The pricing, availability, model capability, caching savings, and beta status described in the source should be checked against current product and API documentation before being treated as stable or independently established facts.

## Source

- [OpenAI: A model guide for the GPT-6 family](https://openai.com/index/practical-guide-building-gpt-6/)
