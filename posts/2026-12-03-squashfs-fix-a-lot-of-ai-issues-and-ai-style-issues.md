---
title: SquashFS 23‑Patch Overhaul Fixes AI and Manual Bugs
meta_description: SquashFS’s 23‑patch series blends AI‑found and manually discovered bugs, adding typed functions, overflow checks, memory limits, and Sashiko fixes.
keywords: SquashFS, kernel patches, AI code review, overflow checks, Sashiko
cover_image: images/2026-12-03-squashfs-fix-a-lot-of-ai-issues-and-ai-style-issues-cover.png
---

![SquashFS 23‑Patch Overhaul Fixes AI and Manual Bugs](images/2026-12-03-squashfs-fix-a-lot-of-ai-issues-and-ai-style-issues-cover.png)

## Background  

SquashFS’s latest 23‑patch series has sparked a lively discussion about the influence of artificial‑intelligence tools on kernel development. The patch set was submitted by Phillip Lougher, who described it as “inspired by the recent spate of AI‑generated code reports.” Only **four patches directly fix AI‑reported issues**; the remainder were uncovered during a careful read‑through and testing of the SquashFS code.

## AI Alerts to Human Review  

The series began as a response to a wave of AI‑generated code reports. The submission’s motivation was to address both the AI‑found problems and any other hidden defects that a human reviewer might spot. The result is a blend of automated insight and manual investigation: four patches directly address the AI‑reported issues, while the remaining patches were discovered through systematic inspection and testing. This shows that AI tools can surface hidden bugs, but thorough human review remains essential for a complete fix.

![Process from AI alerts to final patch release](images/2026-12-03-squashfs-fix-a-lot-of-ai-issues-and-ai-style-issues-diagram.png)
*Process from AI alerts to final patch release*


## Modernising the Code Base  

Patches **1‑6** replace legacy `#define` macros with **typed inline functions**. By making widths and signedness explicit, the code becomes clearer and gives the compiler more information to catch type‑related mistakes early. This modernization also prepares the code for later sanity checks, because the functions now carry precise type information instead of relying on generic macros that can conceal subtle errors.

## Strengthening Checks and Logic Corrections  

A large portion of the series tackles “oversights relating to **variable overflow, arithmetic overflow, variable signedness, or lack of sanity checking of data read from disk**.” All patches **except 1‑8 and 18‑20** fall into this category, meaning that patches **9‑17 and 21‑23** add stronger checks and corrections.

* **Patch 7** corrects an **incorrect offset value in TRACE statements** inside `squashfs_read_inode()`, ensuring that debugging output aligns with the actual data being processed.  
* **Patches 9‑17** introduce a range of sanity checks that verify values read from a SquashFS image, reducing the risk of crashes or exploitable conditions caused by malformed or malicious data.  
* **Patches 21‑22** were added after Google’s Sashiko tool reported additional concerns in the original patch set. They directly address the issues Sashiko highlighted, demonstrating that automated analysis continues to find edge‑case problems even after an extensive review.  
* **Patch 23** prevents Sashiko from getting “stuck in logical contradictions when some sanity checks are introduced later,” helping to keep the filesystem’s internal logic consistent as more checks are layered in.

Together, these changes tighten the handling of data from disk and make the filesystem more robust against both accidental corruption and intentional attacks that rely on overflow tricks.

## Controlling Memory Allocation on Large Filesystems  

Memory usage was another key focus. Patches **17‑19 (and 20)** limit the amount of memory that can be allocated during certain operations. Previously the code could request up to **64 MiB** for very large filesystems—a risky amount on systems with limited RAM. The new logic caps allocations to **four pages**, dramatically lowering the chance of out‑of‑memory failures while still supporting normal operation.

## Community Reaction  

The patch series ignited a public debate about the role of AI in kernel development. Articles such as “SquashFS patches fuel dispute over AI kernel review” (Magica) and “SquashFS Seeing A Lot Of Patch Activity To Deal With AI Nuisances” (Phoronix) highlighted the tension between the desire for reliable code and the added workload on maintainers. Some developers view AI as a valuable assistant that uncovers hidden bugs, while others worry about the “noise” of false positives and the effort required to vet AI‑suggested changes. The discussion underscores a core point: AI can be a powerful catalyst for improvement, but human expertise remains indispensable for validating, contextualising, and polishing the final patches.

## Conclusion  

Phillip Lougher’s 23‑patch series for SquashFS demonstrates a pragmatic blend of AI‑generated insight and hands‑on engineering. By modernising macros, adding thorough overflow and sanity checks, limiting memory allocations, and responding to external tooling like Sashiko, the patches make the filesystem safer and more maintainable. The surrounding community dialogue reminds us that while AI can point out problems, it is the collaborative effort of developers and reviewers that ultimately delivers robust, production‑ready code.