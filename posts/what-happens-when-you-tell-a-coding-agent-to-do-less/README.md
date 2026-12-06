# Local draft: What happens when you tell a coding agent to do less?

First use of `write-research-in-practice`, December 5, 2026. Prepared for publication in a PR dated December 5. Writing, feeds, sitemap, social metadata, related reading, and adjacent navigation are integrated; draft/noindex markers are removed. This does not claim live deployment. Preview this checkout on port 8913. Earlier draft checks are recorded below.

## Editorial brief

- Starting intuition: asking for less code improves the engineering result.
- Intended understanding: an instruction can reduce a measured quantity while leaving the overall result unchanged or making it worse for some models. Expressing priorities is a practical hypothesis, not a result established by this paper.
- Structure: experiment → tradeoff → two instruction choices. About 720 words, with one static prompt comparison. No new skill, workflow framework, or experiment execution.
- The supplied outline owns the author's interpretation and illustrative instructions. They are not attributed as the authors' experimental prompts.

## Evidence notes

Primary source: Desai, Wu, Sengamedu, *Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It*, arXiv:2612.04613v1, submitted December 2, 2026. Abstract lists AgenticSE/AAAI-27 workshop acceptance. Read the HTML methods, results, discussion, and prompt appendix; no released code or models were executed.

| Article claim | Source | Boundary |
| --- | --- | --- |
| OES compares changed lines with a human reference patch | §3.1–3.2 | Reference is one accepted fix; score does not certify code quality. |
| Main comparison: 14 models, 500 Verified tasks | §5 setup, Table 6 | Do not confuse this intervention with the 6,790 historical public-agent pairs. |
| 40% reduction | §3.2 aggregation, §5.1 | Mean of per-model relative reductions in uncapped mean OES over submitted nonempty patches; not a pooled 40% reduction in all code. Authors report bootstrap interval 29–50%. |
| 14% excluding test lines | §5.2 | Different metric/population of lines, not an additive 26-percentage-point attribution or causal mediation estimate. |
| Overall success not significantly changed; individual effects differ | §5.1, Table 6 | GPT-5.4 decline and Sonnet 4.6 gain remain significant after Holm correction. Article does not enumerate model rankings. |
| Main agent could write tests but not execute them | §4, §5 setup | No shell; official held-out tests evaluate submitted patches separately. This does not show less verification was performed by the agent. |
| Original prompt included correctness | Appendix A | Proposed priorities clarify a conflict, rather than adding correctness to a prompt that lacked it. |
| Missing tests caused regressions / every missing test was necessary | Not established | Explicitly rejected in article. |
| Priority-based instruction preserves useful tests while reducing extra code | Not tested | Author proposal; no claimed performance gain. |

## Editorial review

One agent considered these perspectives; no independent reviewers or unfamiliar-reader study.

| Perspective | Criterion and assessment | Limit |
| --- | --- | --- |
| Practitioner | Pass: two context-dependent choices and illustrative wording; neither advertised as universally better. | No real-workflow test. |
| Research-oriented reader | Pass: metric definition, aggregation wording, no-shell caveat, reference limitation, causal boundary, and untested proposal distinguished. | No independent replication. |
| Reader/information design | Pass by inspection: short three-section argument, shared series typography, static comparison with explicit provenance, final question matches opening. | Reader comprehension not checked. |

Rejected additions: model-ranking explorer, new reusable skill, full developer experiment, extra diagrams. They would add burden without advancing this article's chosen point.

## Local checks

Rendered at 1280px, 390px and 320px; no horizontal page overflow. Enlarged text to 200% at 390px; fixed prompt-card reflow, then verified no overflow. Inspected the prompt comparison and opening. Figure labels distinguish illustrative instructions from the study's prompt. Source anchor checks and local assets checked. These checks establish rendering and link behavior, not comprehension or the effectiveness of either instruction.

## Publication preparation — December 5, 2026

Added topical SVG-based artwork and a Writing thumbnail; recorded their social source in the manifest. The existing Knowing and Understanding article was missing from the related-reading inventory, so supplied its two recommendations to let the site builder cover the full inventory. Added a reciprocal recommendation from the work-report article. Nine existing Python checks passed; social and related-reading freshness, feed/sitemap parsing, and whitespace checks passed. Observed Writing → Research filter → article navigation, asset responses, public canonical/social metadata, no draft robots tag, 390/320px reflow, and 200% text at 390px after wrapping adjacent-post links. Inspected the generated social image. No new experiment, independent replication, or reader study was run.
