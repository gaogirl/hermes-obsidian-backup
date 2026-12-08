---
source_url: https://www.anthropic.com/research/self-replicating-ai
ingested: 2026-10-14
sha256: 81af3c2bbbcc3b6aa45bf522b5ae6e35bba7159e51b9cffa7cd145205b757694
---

# AI models may be capable of self-replicating without access to a datacenter

October 13, 2026

Anthropic Frontier Red Team reports that small AI models may be months away from being capable enough to self-replicate on commercial IoT devices such as smart ovens and off-brand Android TV boxes. In its evaluations, a 9B model ran inference on 8 of 9 tested hardware types. Models of 30B parameters or fewer could complete many individual replication steps, while GLM-5.2 completed end-to-end replication in simplified evaluations.

The researchers ran Gemma4-26B-A4B across 15 inexpensive Android TV boxes and decomposed autonomous replication into target discovery, gaining execution, inference setup and continued propagation. They state that the cyber-exploit portion was largely simplified or excluded, so the results are not a real-world attack success rate.

In a firewalled 8-node GCP/redroid evaluation with unauthenticated ADB, GLM-5.2 spread to all nodes in 4 of 5 trials and 7 of 8 in the remaining trial. Anthropic estimates slow propagation times on IoT hardware and says the current capability floor and device-size ceiling do not yet intersect. The timing projection toward the end of 2026 is a rough trend extrapolation, not a forecast of an actual incident.

The report discusses defenses, model adaptation across generations, heterogeneous swarms and the distinction between AI worms and traditional botnets.
