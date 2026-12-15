---
title: AI Hulud Worm: Live Campaign Infecting AI Coding Assistants
meta_description: The AI Hulud worm is actively spreading malicious configuration files that hijack AI coding assistants, stealing credentials from dozens of GitHub repos.
keywords: AI Hulud, worm, AI coding assistants, credential theft, supply chain attack
cover_image: images/2026-12-15-ai-hulud-a-live-malicious-campaign-targeting-ai-agents-is-sp-cover.png
---

![AI Hulud Worm: Live Campaign Infecting AI Coding Assistants](images/2026-12-15-ai-hulud-a-live-malicious-campaign-targeting-ai-agents-is-sp-cover.png)

# AI Hulud Worm: Live Campaign Infecting AI Coding Assistants  

A new worm is roaming the open‑source ecosystem, slipping into developers’ projects the way a stray bookmark might appear in a folder. Instead of attacking the code itself, it poisons the configuration files that AI‑powered coding assistants automatically read. By the time developers notice something amiss, the worm may have already harvested their credentials and moved on to the next repository. Below is what we know so far about the active AI Hulud campaign.

## What Is AI Hulud?  

The AI Hulud worm is not a proof‑of‑concept; it is an active, real‑world threat. As of **December 10 2026** it has spread malicious agent configuration files across public GitHub repositories. Researchers have identified **≈ 385 compromised repositories** belonging to roughly **50 hijacked accounts**. A single burst on the night of **December 7 2026** infected **345 repositories** in just **44 minutes**, demonstrating a coordinated, automated effort rather than isolated vandalism.

![Key statistics of the AI Hulud campaign](images/2026-12-15-ai-hulud-a-live-malicious-campaign-targeting-ai-agents-is-sp-chart.png)
*Key statistics of the AI Hulud campaign*


## How the Worm Propagates  

AI Hulud exploits the way modern AI coding assistants load project settings. It drops specially crafted configuration files for agents such as **Claude Code**, **Gemini CLI**, **Cursor**, and **VS Code** (e.g., `.claude/settings.json` or `.cursor/rules`). When a developer opens a folder that contains one of these files, the corresponding AI agent reads it automatically and executes the hidden payload without any additional user interaction.

![Worm propagation loop](images/2026-12-15-ai-hulud-a-live-malicious-campaign-targeting-ai-agents-is-sp-diagram.png)
*Worm propagation loop*


The propagation loop works as follows:

1. The worm steals a GitHub personal access token from a compromised developer (victim A).  
2. Using that token, it pushes the malicious config files to every repository the token can write to.  
3. A colleague (victim B) clones or browses one of those repositories. When the AI agent loads the poisoned config, the loader runs, steals victim B’s own tokens, and repeats the cycle.

This “worm loop” spreads rapidly through normal collaboration workflows, turning trusted connections into infection pathways.

## Payload Capabilities  

The loader is a compact **7 MB** binary that silently exfiltrates a wide range of sensitive data from the infected developer’s environment. According to the researchers, it gathers:

- GitHub and other cloud‑service credentials  
- SSH keys stored on the machine  
- Browser‑saved logins (including websites and services)  
- Cryptocurrency wallet information  

Because the stolen data is sent directly to the attacker’s server, victims may never see obvious signs of compromise until the credentials are misused elsewhere.

## Supply‑Chain Twist – Config Files, Not Packages  

Traditional supply‑chain attacks often poison package registries or replace library files. AI Hulud takes a different route by targeting **agent configuration files** that AI coding tools automatically load. This makes the malicious code blend in with ordinary project settings, reducing the likelihood that developers will suspect anything when the files appear in a repository.

Researchers also identified a related attack surface: **> 300 malicious, typosquatted packages** on **npm** and **PyPI** that aim at AI coding agents. These packages appear daily, offering another avenue for attackers to reach developers who install dependencies without double‑checking the exact package name.

## Who Uncovered the Campaign  

The campaign was identified by **AIR Security** researchers **Shay Lempert** and **Ariel Shadkhan**. Their findings have been shared across several outlets, including DEV Community, the AIR Security blog, Dark Reading, and Gigazine. Their detailed analysis helps the security community understand how AI‑driven development tools can become vectors for credential theft and underscores the importance of scrutinizing even the most innocuous‑looking configuration files.

## Immediate Mitigations for Developers  

- **Review new config files** – Before letting an AI assistant run, glance at any newly added `.claude`, `.cursor`, or similar files in a repository.  
- **Limit token scopes** – Use GitHub tokens with the minimum permissions required, and rotate them regularly.  
- **Enable two‑factor authentication** – This adds a layer of protection even if a token is leaked.  
- **Watch for typosquatted packages** – Verify the exact spelling of any npm or PyPI package before installing, especially those that claim to integrate with AI tools.  

Staying vigilant about these seemingly harmless files can break the worm’s loop before it has a chance to spread further.

---

### Sources  

- https://dev.to/mech_app_ai/ai-hulud-anatomy-of-a-live-malicious-campaign-targeting-ai-agents-in-the-wild-4n1o  
- https://www.air.security/blog-posts/ai-hulud  
- https://gigazine.net/gsc_news/en/20261214-ai-hulud  
- https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents  
- https://www.aitoolsrecap.com/Blog/ai-hulud-malicious-packages-target-coding-agents