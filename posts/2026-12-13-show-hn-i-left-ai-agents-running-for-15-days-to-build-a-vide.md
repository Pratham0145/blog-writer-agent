---
title: AI Agents Built a Video Codec in 15 Days – Lessons Learned
meta_description: A 15‑day autonomous run let AI agents design a video codec, revealing key insights on behavioral anchoring, memory, orchestration, and infrastructure.
keywords: AI agents, video codec, long‑running AI, behavioral anchoring, AI infrastructure
cover_image: images/2026-12-13-show-hn-i-left-ai-agents-running-for-15-days-to-build-a-vide-cover.png
---

![AI Agents Built a Video Codec in 15 Days – Lessons Learned](images/2026-12-13-show-hn-i-left-ai-agents-running-for-15-days-to-build-a-vide-cover.png)

# Show HN: I left AI agents running for 15 days to build a video codec  

The idea of letting a swarm of language‑model agents “just work” on a hard engineering problem feels like science‑fiction, but a recent Hacker News post shows it’s already happening. In a 15‑day autonomous run, a team of agents tried to design a video codec from scratch. The experiment surfaced practical lessons about keeping AI agents coherent, providing them memory, and why the surrounding infrastructure matters as much as the models themselves.

## The experiment in a nutshell  

The original Show HN post, submitted by **bernandocribben**, announced that a set of AI agents had been left to run for 15 days with the sole goal of producing a working video codec — a task that normally requires weeks of human engineering effort 【https://news.ycombinator.com/item?id=50866957】. The run mirrors an earlier 15‑day simulation called the “Emergence AI Town,” where several language‑model agents were tasked with a complex engineering challenge. In both cases, the agents operated without human intervention after the initial launch, handing work off from one role to the next as the project progressed 【https://www.mindstudio.ai/blog/ai-agents-long-running-tasks-emergence-experiment】.

## Behavioral anchoring keeps agents on track  

A clear takeaway is the importance of “behavioral anchoring.” The MindStudio blog explains that agents which maintained a strong, role‑specific policy and a set of constraints stayed coherent for the full 15 days. By contrast, higher‑capacity models that lacked such anchoring tended to drift away from the original task or simply stopped making progress. In practice, anchoring meant giving each agent a fixed description of its responsibilities—e.g., “design compression algorithm,” “write test harness,” “evaluate bitrate versus quality”—and reinforcing those boundaries throughout the run. This discipline prevented the system from spiraling into unrelated conversations and kept the overall workflow moving forward.

## Memory matters: persistent state and replay buffers  

Long‑running projects expose a weakness that short experiments hide: the need for a reliable memory layer. The same MindStudio analysis notes that agents equipped only with a powerful LLM quickly lose context when the task stretches over days. Adding persistent state—such as a replay buffer that records decisions, intermediate code, and test results—gave the agents a way to pick up exactly where they left off after each iteration. The memory architecture acted like a shared notebook, allowing any agent to read past actions, verify assumptions, and avoid repeating mistakes. Without it, a single misstep could cascade into a dead‑end that the agents could not recover from.

## Orchestration and clear hand‑offs  

Even with anchored roles and memory, the system still needed a supervisor to keep the pipeline flowing. The blog emphasizes that a dedicated orchestrator that enforces workflow continuity dramatically improved success rates. The orchestrator’s job was to monitor each agent’s output, decide when a hand‑off was due, and trigger the next role in the chain. By formalizing these transitions, the team avoided “orphaned” tasks where an agent finished its work but no one picked up the next step. This structure mirrors how human engineering teams operate: clear responsibilities, scheduled reviews, and a project manager who ensures nothing falls through the cracks.

## Infrastructure limits: sandbox timeouts and emerging solutions  

Running a process for 15 days is not just a software challenge; it bumps up against the practical limits of current cloud sandboxes. Most sandbox providers automatically terminate a process after roughly 24 hours, meaning developers must rebuild state every day — a painful interruption for any long‑running AI experiment. The post references projects like **Superserve**, which uses Firecracker micro‑VMs to eliminate that timeout, offering a more stable environment for continuous runs. While Superserve is still early in adoption, its promise is clear: give AI agents the same uninterrupted compute resources that traditional software pipelines have enjoyed for decades.

## Looking ahead: from demo to startup  

The author of the Show HN post also hinted that the project could evolve into a startup, noting “Consider applying for YC’s Spring 2027 batch! Applications are open till February 15.” This suggests that the 15‑day codec build is being positioned not only as a proof of concept but also as a potential commercial demo. If the team can tighten the orchestration, improve memory handling, and secure reliable long‑run infrastructure, a fully autonomous AI‑driven codec could become a marketable product.

## Conclusion  

Leaving AI agents to “just work” on a multi‑week engineering problem reveals more than the capabilities of large language models. It surfaces the need for behavioral anchoring, persistent memory, disciplined orchestration, and sandbox environments that can stay alive for weeks. The 15‑day video‑codec experiment shows that, with the right safeguards, autonomous agents can make meaningful progress on complex tasks—yet it also reminds us that the surrounding system architecture is just as critical as the models themselves.