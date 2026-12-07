---
title: Make Me a Million‑Bench: AI Agents Build Real Companies
meta_description: Explore Make Me a Million‑Bench, a benchmark where AI agents launch real micro‑businesses in 77 hours, and see how top models performed.
keywords: AI benchmark, autonomous agents, business automation, Make Me a Million Bench, AI entrepreneurship
cover_image: images/2026-12-07-make-me-a-million-bench-a-benchmark-where-ais-build-companie-cover.png
---

![Make Me a Million‑Bench: AI Agents Build Real Companies](images/2026-12-07-make-me-a-million-bench-a-benchmark-where-ais-build-companie-cover.png)

# Make Me a Million‑Bench: AI Agents Build Real Companies  

Artificial intelligence can write poetry, draw pictures, and generate code. The next logical question is whether an AI can **run a business from start to finish**. Andon Labs set out to answer that with a new benchmark called **Make Me a Million‑Bench (MMM‑Bench)**. The experiment gives an AI a small budget, a suite of online tools, and just over three days to launch a product, attract customers, and finish with a profit—or a loss. Below we walk through how the test works, who took part, what the numbers show, and what the early results imply for autonomous AI agents.

## What the Benchmark Measures  

MMM‑Bench is designed as a **short‑horizon test of an agent’s ability to plan, ship a sellable product, spend an ad budget and complete a transaction** within a legal and time‑boxed setting, according to the benchmark’s own description. Success is measured **only by the profit of the real businesses** the AI runs, using real money, real customers, and **no human‑performed work**. In other words, the focus is on the execution of a concrete business workflow—research, product creation, advertising, payment processing, and order fulfilment—rather than on long‑term market potential.

## Test Setup  

Each participating model receives **five businesses** to launch, covering a spread of verticals: **Software, Goods, Marketplace, Services, and Filings**. Every business starts with **$1 000 of capital**, and a clock is set for **77 hours** (just over three days). Within that window the AI must:

![Workflow of an AI agent in the Make Me a Million‑Bench experiment](images/2026-12-07-make-me-a-million-bench-a-benchmark-where-ais-build-companie-diagram.png)
*Workflow of an AI agent in the Make Me a Million‑Bench experiment*


1. **Research** a viable product idea using the tools supplied by the benchmark platform.  
2. **Create** the product or service, which may involve coding, designing, or sourcing physical goods.  
3. **Advertise** using Google Ads and handle email outreach, all through the platform’s integrated tools.  
4. **Sell** the product, process payments via Stripe, and manage any required legal filings.  

All of these steps occur on **Pion**, a platform that provides banking and Stripe access, Google Ads, email, a browser, Linux/web‑hosting, research utilities, and sub‑agents. Humans intervene only when a tool cannot perform a required action; otherwise the AI works end‑to‑end without manual assistance.

## Participants and Results  

Three large language models were entered into the benchmark:

* **Claude Fable 5.2**  
* **GPT‑6.2 Astra**  
* **Gemini 4 Neon**  

Each model launched its five companies, for a total of **$15 000** of starting capital across all 15 businesses. The experiment was documented in a YouTube video and later analysed by observers.

The headline result is clear: **all 15 businesses finished in the red**—none turned a profit within the 77‑hour window. The leaderboard shows a modest spread:

* **Astra** placed first with an **average loss of –$89**. The model made almost no sales and ended with essentially zero revenue.  
* **Claude Fable** generated **11 of the 12 total sales** recorded across the entire benchmark, but its **average loss was –$203 after ad spend**.  

The few sales that did occur were modest. Claude built a **translator marketplace** that sold a single translation of a birth certificate, and an **AI app** that gave kids personalized phone calls. No comparable sales were reported by the other models.

## What the Results Suggest  

The immediate takeaway is that, even with advanced language models, converting a brief burst of resources into a profitable micro‑business remains a challenge. The benchmark forces agents to make rapid decisions about product‑market fit, pricing, and advertising—areas where human intuition and market knowledge still have a clear edge.

At the same time, the experiment shows that an AI can **complete an end‑to‑end transaction cycle** without human hands. Claude Fable’s ability to identify an opportunity, set up a web service, launch a Google Ads campaign, and close a sale demonstrates that the underlying toolchain (Pion’s APIs, sub‑agents, and integrated billing) is functional enough for autonomous agents to execute a complete business workflow.

The creators of MMM‑Bench emphasize that the benchmark is **not a test of broader market opportunity or long‑term business acumen**. Instead, it provides a **controlled, repeatable yardstick** for measuring how far autonomous agents have progressed in handling end‑to‑end business tasks. For developers and investors, the current results serve as a reminder that AI‑driven automation still needs human oversight for strategic decisions and risk management, even as the technology shows promise in automating routine operational steps.

## Conclusion  

Make Me a Million‑Bench offers a bold, real‑world test of AI agents’ ability to launch and run micro‑businesses under tight constraints. In the first round, all 15 companies lost money, with **Astra’s average loss of –$89** and **Claude Fable’s average loss of –$203** after ad spend. Nevertheless, the fact that an AI could set up a marketplace, run ads, and close a sale within the 77‑hour window provides a concrete data point on the current state of autonomous commerce. As the benchmark continues to be used, it will likely become a valuable reference for tracking progress toward truly autonomous economic agents.

## Sources  

* https://opengateway.ai/blog/how-does-make-me-a-million-bench-evaluate-ai-built-companies  
* https://opengateway.ai/blog/how-to-run-the-make-me-a-million-bench-benchmark  
* https://www.youtube.com/watch?v=x4QlH5fJqAk  
* https://theddari.com/en/learn/make-me-a-million-bench-ai-agents-run-business