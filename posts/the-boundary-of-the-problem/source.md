---
title: "The Boundary of the Problem"
date: 2026-12-09
draft: false
---

# The Boundary of the Problem

> There are no separate systems. The world is a continuum. Where to draw a boundary around a system depends on the purpose of the discussion—the questions we want to ask.
>
> — Donella Meadows, Thinking in Systems

When faced with a problem, we tend to direct our attention toward finding a solution. We gather information, identify constraints, compare alternatives, and attempt to determine which intervention would produce the best result.

We often assume we have already defined the problem adequately.

**But defining a problem requires making decisions about what belongs to it.** We select certain activities, relationships, and consequences as relevant while leaving others outside our analysis.

These decisions establish the boundary of the problem.[^boundaries] They influence not only the solutions we consider but also our understanding of what makes the problem worth solving.

## The necessity of boundaries

Our capacity to understand reality is limited. We cannot simultaneously account for every relationship, dependency, and consequence of an intervention.

We therefore introduce boundaries. We divide organizations into departments, software into components, and scientific inquiry into disciplines. By isolating parts of a system, we make them easier to understand.

But decomposition has a cost.

As Donella Meadows observes in Thinking in Systems, “The greatest complexities arise exactly at boundaries.”

Consider a software system whose components have all passed their tests. When connected, they may still behave in unexpected ways: a delay in one can trigger a retry in another, adding load and causing further delays.

Studying the components separately can hide these interactions. The complexity was there all along; our analysis left it out.

<style>
.complexity-figure{margin:2.5rem 0;padding:1.5rem;border:1px solid #d6d8ce;border-radius:12px;background:#eeeee5;color:#293e36;font-family:'DM Sans',sans-serif}.complexity-figure *{box-sizing:border-box}.complexity-figure .cf-kicker{font-size:.72rem;text-transform:uppercase;letter-spacing:.12em;color:#52665b;margin:0 0 .5rem}.complexity-figure h3{font-family:'Source Serif 4',serif;font-size:1.55rem;line-height:1.2;margin:0 0 1.2rem}.cf-label{font-size:.72rem;text-transform:uppercase;letter-spacing:.08em;color:#52665b;margin-bottom:.7rem}.cf-isolated{display:grid;grid-template-columns:repeat(3,1fr);gap:.6rem}.cf-node{background:#faf9f3;border:1px solid #b7c8b8;border-radius:7px;padding:.8rem;text-align:center;font-size:.82rem;line-height:1.4}.cf-node strong{display:block;font-size:.9rem;margin-bottom:.3rem}.cf-node span{color:#52665b;font-size:.76rem}.cf-rule{font-size:.8rem;color:#52665b;line-height:1.5;margin:.8rem 0 1.3rem}.cf-reveal summary{cursor:pointer;min-height:44px;padding:.8rem 1rem;margin-bottom:1rem;border:1px solid #658673;border-radius:6px;background:#e7eee4;font-size:.9rem;font-weight:600}.cf-reveal summary:focus-visible{outline:3px solid #24563f;outline-offset:3px}.cf-hide{display:none}.cf-reveal[open] .cf-show{display:none}.cf-reveal[open] .cf-hide{display:inline}.cf-system{padding:1rem;background:#faf9f3;border:1px solid #cdd6c8;border-radius:8px}.cf-flow{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;align-items:center;gap:.4rem}.cf-flow .cf-node{background:#e7eee4;padding:.75rem .3rem}.cf-arrow{font-size:1.25rem;color:#64836d}.cf-feedback{margin:.6rem 1rem 0;padding:.6rem .5rem;border:1px solid #b19766;border-top:0;border-radius:0 0 8px 8px;text-align:center;color:#77613a;font-size:.78rem;line-height:1.4}.cf-loop{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:.45rem;margin-top:1rem}.cf-loop span{padding:.4rem .55rem;border:1px solid #c5ad7d;background:#f4ecda;border-radius:5px;font-size:.8rem}.cf-loop b{font-weight:400;color:#77613a}.cf-loop-return{text-align:center;font-size:.78rem;line-height:1.5;color:#77613a;margin:.6rem 0}.cf-notes{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;margin-top:1rem}.cf-note{border-top:2px solid #b19766;padding-top:.6rem;font-size:.8rem;line-height:1.5}.cf-note strong{display:block;font-size:.85rem;margin-bottom:.2rem}.cf-result{margin-top:1rem;padding:.8rem;background:#eee7d7;border-radius:6px;font-size:.85rem;line-height:1.5}.complexity-figure figcaption{font-size:.82rem;line-height:1.5;color:#526357;margin-top:1rem;text-align:left}.complexity-figure figcaption strong{color:#354d40}@media(max-width:560px){.complexity-figure{padding:1rem}.cf-isolated{gap:.35rem}.cf-node{padding:.6rem .3rem}.cf-node strong{font-size:.8rem}.cf-flow{gap:.2rem}.cf-system{padding:.75rem}.cf-notes{grid-template-columns:1fr}}
</style>
<figure class="complexity-figure" id="complexity-figure" aria-labelledby="complexity-title">
<p class="cf-kicker">The necessity of boundaries</p>
<h3 id="complexity-title">What do the component tests leave out?</h3>
<div class="cf-label">Viewed separately</div>
<div class="cf-isolated">
<div class="cf-node"><strong>Sender</strong><span>Sends a request.<br>Retries if it times out.</span></div>
<div class="cf-node"><strong>Processor</strong><span>Handles requests.<br>Returns a result.</span></div>
<div class="cf-node"><strong>Recorder</strong><span>Saves each result.<br>Confirms the write.</span></div>
</div>
<p class="cf-rule">Each component follows its own rules. What happens when they work together?</p>
<details class="cf-reveal">
<summary><span class="cf-show">Reveal the interactions</span><span class="cf-hide">Hide the interactions</span></summary>
<div class="cf-system">
<div class="cf-label">Working together</div>
<div class="cf-flow" aria-label="Requests flow from Sender to Processor to Recorder">
<div class="cf-node"><strong>Sender</strong></div><span class="cf-arrow" aria-hidden="true">→</span>
<div class="cf-node"><strong>Processor</strong></div><span class="cf-arrow" aria-hidden="true">→</span>
<div class="cf-node"><strong>Recorder</strong></div>
</div>
<div class="cf-feedback">← If completion arrives after the timeout, the sender retries</div>
<div class="cf-loop" aria-label="Reinforcing loop: delay leads to timeout, retry, additional load, and further delay">
<span>Delay</span><b aria-hidden="true">→</b><span>Timeout</span><b aria-hidden="true">→</b><span>Retry</span><b aria-hidden="true">→</b><span>Additional load</span><b aria-hidden="true">→</b><span>Further delay</span>
</div>
<div class="cf-loop-return">↺ Further delay can trigger more timeouts and retries.</div>
<div class="cf-result"><strong>Possible system behaviour:</strong> growing queues and repeated work, despite each component following its local rules.</div>
</div>
</details>
<figcaption><strong>Figure 1.</strong> An illustrative software system without coordinated retry handling. The behaviour depends on timing and feedback across component boundaries; inspecting the components separately does not establish how their combination behaves.</figcaption>
</figure>

We still need boundaries to make a system understandable. Where we draw them depends on what we want to explain.

## From performance to value

Imagine a hospital where nurses copy patient information between systems. New software cuts the time spent on that task by 80 percent, freeing nurses for other work.

Will it also make beds available sooner? That depends on what is holding up discharge. Compare the two situations below.

<style>
.hospital-figure{margin:2.5rem 0;padding:1.5rem;border:1px solid #d6d8ce;border-radius:12px;background:#eeeee5;color:#293e36;font-family:'DM Sans',sans-serif}
.hospital-figure *{box-sizing:border-box}.hospital-figure .hf-kicker{font-size:.72rem;text-transform:uppercase;letter-spacing:.12em;color:#52665b;margin:0 0 .5rem}.hospital-figure h3{font-family:'Source Serif 4',serif;font-size:1.55rem;line-height:1.2;margin:0 0 1rem}.hf-intervention{padding:1rem;background:#dae6dc;border-radius:8px;font-size:.95rem;line-height:1.5;margin-bottom:1.2rem}.hf-intervention strong{display:block;color:#24563f;font-size:1.1rem}.hf-grid{display:grid;grid-template-columns:1fr 1fr;gap:1rem}.hf-case{background:#faf9f3;border:1px solid #d9dcd2;border-radius:8px;padding:1rem}.hf-case h4{font-size:1rem;line-height:1.4;margin:0 0 1rem;font-family:'DM Sans',sans-serif}.hf-case .hf-label{display:block;font-size:.7rem;text-transform:uppercase;letter-spacing:.09em;color:#697468;margin-bottom:.35rem}.hf-step{border:1px solid #d5d9d0;padding:.8rem;border-radius:6px;font-size:.9rem;line-height:1.4;background:#fffef9}.hf-step strong{display:block;margin-bottom:.25rem}.hf-step small{font-size:.8rem;display:block;color:#55685d}.hf-step.hf-faster{border-color:#91b19a;background:#edf4ec}.hf-step.hf-wait{border-color:#c5ad7d;background:#f4ecda}.hf-plus{text-align:center;color:#6c7c70;font-size:1.1rem;line-height:1.5}.hf-gate{border:1px solid #b8c5b7;border-top:0;border-radius:0 0 6px 6px;text-align:center;padding:.6rem .3rem;font-size:.75rem;line-height:1.4;margin:0 .5rem}.hf-shared{padding:.7rem 0 0;font-size:.85rem;color:#354d40;font-weight:600}.hf-arrow{text-align:center;color:#6c7c70;font-size:1.25rem;line-height:1.5}.hf-outcome{border-top:2px solid #668d73;margin-top:1rem;padding-top:.8rem;font-size:.9rem;line-height:1.5}.hf-outcome strong{display:block}.hf-case:last-child .hf-outcome{border-color:#b19766}.hospital-figure figcaption{font-size:.82rem;line-height:1.5;color:#526357;margin-top:1rem;text-align:left}.hospital-figure figcaption strong{color:#354d40}@media(max-width:560px){.hf-grid{grid-template-columns:1fr}.hospital-figure{padding:1rem}}
</style>
<figure class="hospital-figure" id="hospital-figure" aria-labelledby="hospital-figure-title">
<p class="hf-kicker">From performance to value</p>
<h3 id="hospital-figure-title">Will faster paperwork free a bed sooner?</h3>
<div class="hf-intervention"><strong>80% less time to transfer patient information</strong>The technical improvement is identical in both situations.</div>
<div class="hf-grid">
<section class="hf-case" aria-label="Information is the last prerequisite">
<h4><span class="hf-label">Situation A</span>Information is ready last</h4>
<div class="hf-step hf-faster"><strong>Patient information</strong><small>Ready sooner with automation</small></div>
<div class="hf-plus" aria-hidden="true">+</div>
<div class="hf-step"><strong>Physician authorization</strong><small>Already available</small></div>
<div class="hf-gate">Both prerequisites must be ready</div>
<div class="hf-arrow" aria-hidden="true">↓</div>
<div class="hf-step"><strong>Discharge can proceed sooner</strong><small>Assuming other discharge requirements are met</small></div>
<div class="hf-outcome"><strong>Bed may become available sooner</strong>Other patients may get a bed sooner.</div>
</section>
<section class="hf-case" aria-label="Authorization is the last prerequisite">
<h4><span class="hf-label">Situation B</span>Authorization is ready last</h4>
<div class="hf-step hf-faster"><strong>Patient information</strong><small>Ready sooner with automation</small></div>
<div class="hf-plus" aria-hidden="true">+</div>
<div class="hf-step hf-wait"><strong>Physician authorization</strong><small>Still waiting for the physician</small></div>
<div class="hf-gate">Both prerequisites must be ready</div>
<div class="hf-arrow" aria-hidden="true">↓</div>
<div class="hf-step"><strong>Discharge still waits</strong><small>Discharge still depends on the physician’s authorization</small></div>
<div class="hf-outcome"><strong>Little change in bed availability</strong>The task improves, but the limiting delay persists.</div>
</section>
</div>
<div class="hf-shared">Administrative time is saved in both situations.</div>
<figcaption><strong>Figure 2.</strong> Both conditions must be met before discharge; what changes is which one is ready last. The figure does not estimate how much sooner a bed becomes available.</figcaption>
</figure>

When patients are waiting for their information to be transferred, automation can help them leave sooner. When they are waiting for a physician to authorize discharge, the faster transfer may do little to shorten their stay.

**Saving nurses’ time does not, by itself, tell us whether more beds will become available.**

Measuring the task tells us how much time the software saves. To judge its effect on bed availability, we need to examine the discharge process.

It is easy to measure a faster task and assume the whole process works better. To know whether it does, we need to see how that task affects the rest of the process.

## Facts, values, and boundaries

In the hospital example, we chose an outcome—bed availability—and asked whether automation would help achieve it. **But choosing the outcome is itself a judgment.** Nurses may value less administrative work even when patients cannot leave sooner.

Whose experience should count when we judge an improvement?

Consider a city introducing an automated system for managing traffic signals.

From the perspective of vehicle movement, the intervention might represent a clear improvement. Average travel times decrease, intersections become more efficient, and fewer vehicles remain stationary.

But suppose the system increases waiting times for pedestrians.

<style>
.essay-illustration{margin:2.4rem 0;color:#354d40}.essay-illustration svg{display:block;width:100%;height:auto;max-height:340px;margin:auto}.essay-illustration figcaption{max-width:36rem;margin:.8rem auto 0;font-family:'DM Sans',sans-serif;font-size:.85rem;line-height:1.5;text-align:center;color:#526357}.essay-illustration svg text{font-family:'DM Sans',sans-serif}
</style>
<figure class="essay-illustration" id="intersection-figure" aria-label="Two ways of framing the same intersection">
<svg viewBox="0 0 680 310" role="img" aria-labelledby="attention-title attention-desc">
<title id="attention-title">Whose time counts?</title><desc id="attention-desc">A small frame surrounds cars moving along a road. A broader frame also includes people waiting to cross. The scene stays the same; the frame changes whose experience is considered.</desc>
<path d="M70 153 C220 149 460 154 610 151 L610 233 C460 229 220 234 70 230Z" fill="#dce1d6"/>
<path d="M70 192 C240 189 450 195 610 192" stroke="#faf9f3" stroke-width="2" stroke-dasharray="13 13" fill="none"/>
<g fill="#f8f6ee"><path d="M440 157l35 -1v7l-35 1Z"/><path d="M440 170l35 -1v7l-35 1Z"/><path d="M440 183l35 -1v7l-35 1Z"/><path d="M440 196l35 -1v7l-35 1Z"/><path d="M440 209l35 -1v7l-35 1Z"/><path d="M440 222l35 -1v7l-35 1Z"/></g>
<g stroke="#42654e" stroke-width="2" fill="#a2b69a"><rect x="175" y="163" width="65" height="24" rx="8" transform="rotate(-2 207 175)"/><rect x="321" y="203" width="65" height="24" rx="8" transform="rotate(1 353 215)"/></g>
<g fill="#edf1e6"><rect x="192" y="166" width="13" height="17" rx="3"/><rect x="359" y="206" width="13" height="17" rx="3"/></g>
<path d="M247 174h27l-6-5m6 5-6 5 M314 215h-25l6-5m-6 5 6 5" stroke="#42654e" stroke-width="2" fill="none" stroke-linecap="round"/>
<g stroke="#927541" stroke-width="3" stroke-linecap="round" fill="none"><circle cx="449" cy="109" r="6" fill="#b29b66" stroke="none"/><path d="M449 120v13m-9-6 9-7 9 7m-9 6-7 12m7-12 7 12"/><circle cx="476" cy="109" r="6" fill="#b29b66" stroke="none"/><path d="M476 120v13m-9-6 9-7 9 7m-9 6-7 12m7-12 7 12"/></g>
<path d="M152 147 Q268 141 406 148 L407 241 Q281 246 150 240 Z" fill="none" stroke="#547761" stroke-width="2.2"/>
<path d="M113 69 Q327 61 526 71 L530 267 Q324 275 110 266 Z" fill="none" stroke="#a58b55" stroke-width="2.2" stroke-dasharray="8 6"/>
<text x="155" y="136" fill="#42654e" font-size="16">Drivers’ time</text>
<text x="325" y="51" fill="#826a3b" font-size="16">Drivers’ and pedestrians’ time</text>
</svg>
<figcaption><strong>Figure 3.</strong> The same intersection. A different choice about whose time counts.</figcaption>
</figure>

An assessment that counts only drivers’ travel times would miss the cost to pedestrians. Once their waiting time counts too, we have to decide whether the benefit to drivers justifies that cost.

People could agree on exactly how much time each group gains or loses and still disagree about whether the change is worthwhile. More accurate measurements alone would not settle that disagreement: it also concerns whose time matters and how we weigh the trade-off.

This is the question Werner Ulrich examines through boundary critique: how our choice of boundaries shapes both the evidence we consider and what we count as an improvement.

## Understanding and intervention

If a problem belongs to a larger system, does solving it require intervening in that entire system?

Not necessarily.

To organize these questions, we can distinguish three boundaries:

* The boundary of value: the outcomes and interests against which we evaluate an improvement.
* The boundary of understanding: the relationships we need to investigate to assess how an intervention affects those outcomes.
* The boundary of intervention: the parts of the system we actually intend to change.

These boundaries need not coincide.

<style>
.boundaries-figure{margin:2.5rem 0;padding:1.5rem;border:1px solid #d6d8ce;border-radius:12px;background:#eeeee5;color:#293e36;font-family:'DM Sans',sans-serif}.boundaries-figure *{box-sizing:border-box}.boundaries-figure .bf-kicker{font-size:.72rem;text-transform:uppercase;letter-spacing:.12em;color:#52665b;margin:0 0 .5rem}.boundaries-figure h3{font-family:'Source Serif 4',serif;font-size:1.55rem;line-height:1.2;margin:0 0 1.3rem}.bf-panel{background:#faf9f3;border:1px solid #ccd6cb;border-left:4px solid #658673;border-radius:7px;padding:1rem 1.1rem}.bf-panel h4{font-family:'DM Sans',sans-serif;font-size:1rem;margin:0 0 .3rem;line-height:1.4}.bf-question{font-size:.95rem;line-height:1.45;margin:0 0 .65rem!important}.bf-example{font-size:.82rem;line-height:1.5;color:#52665b;border-top:1px solid #dfe3d9;padding-top:.65rem}.bf-example span{font-size:.68rem;letter-spacing:.07em;text-transform:uppercase;display:block;margin-bottom:.2rem}.bf-understanding{border-left-color:#8b9561}.bf-intervention{border-left-color:#b19766}.bf-connector{display:grid;grid-template-columns:1fr 1fr;gap:1rem;padding:.6rem .4rem}.bf-direction{display:flex;align-items:center;gap:.6rem;font-size:.76rem;line-height:1.4;color:#4e6558}.bf-direction b{font-size:1.5rem;font-weight:400;color:#587963}.bf-direction:last-child{border-left:1px solid #cdd5c8;padding-left:1rem}.bf-return{display:flex;gap:.7rem;align-items:flex-start;margin-top:1rem;padding:.8rem 1rem;border:1px dashed #a3b39f;border-radius:7px;font-size:.82rem;line-height:1.5}.bf-return b{font-size:1.4rem;line-height:1.1;color:#587963}.boundaries-figure figcaption{font-size:.82rem;line-height:1.5;color:#526357;margin-top:1rem;text-align:left}.boundaries-figure figcaption strong{color:#354d40}@media(max-width:560px){.boundaries-figure{padding:1rem}.bf-connector{gap:.65rem}.bf-direction{font-size:.73rem;gap:.35rem}.bf-direction:last-child{padding-left:.65rem}}
</style>
<figure class="boundaries-figure" id="three-boundaries-figure" aria-labelledby="three-boundaries-title">
<p class="bf-kicker">Understanding and intervention</p>
<h3 id="three-boundaries-title">Three boundaries. Different questions.</h3>
<section class="bf-panel" aria-label="Boundary of value">
<h4>Value</h4><p class="bf-question">Which outcomes and whose interests matter?</p>
<div class="bf-example"><span>In the hospital example</span>Bed availability and patients waiting for treatment.</div>
</section>
<div class="bf-connector">
<div class="bf-direction"><b aria-hidden="true">↓</b><span>Value directs what we need to investigate.</span></div>
<div class="bf-direction"><b aria-hidden="true">↑</b><span>Investigation can reveal overlooked interests or outcomes.</span></div>
</div>
<section class="bf-panel bf-understanding" aria-label="Boundary of understanding">
<h4>Understanding</h4><p class="bf-question">Which relationships influence those outcomes?</p>
<div class="bf-example"><span>In the hospital example</span>How information transfer, physician authorization, and other discharge steps affect bed availability.</div>
</section>
<div class="bf-connector">
<div class="bf-direction"><b aria-hidden="true">↓</b><span>Understanding helps us choose where to act—or whether to act.</span></div>
<div class="bf-direction"><b aria-hidden="true">↑</b><span>Evaluating a change can reveal dependencies we overlooked.</span></div>
</div>
<section class="bf-panel bf-intervention" aria-label="Boundary of intervention">
<h4>Intervention</h4><p class="bf-question">What do we intend to change?</p>
<div class="bf-example"><span>In the hospital example</span>Automate information transfer, if that change contributes to the outcome we value.</div>
</section>
<div class="bf-return"><b aria-hidden="true">↺</b><span><strong>Return to value:</strong> Does the proposed change improve the outcomes that matter? The answer may prompt us to revisit any of the three boundaries.</span></div>
<figcaption><strong>Figure 4.</strong> The scope of understanding can extend beyond the scope of intervention. Arrows show how the questions inform and revise one another, rather than a fixed sequence or a requirement that the boundaries nest.</figcaption>
</figure>

Returning to the hospital, we might need to understand the discharge process to judge the value of automating just one task. That investigation could show that a small change would help patients leave sooner, or that another delay would prevent it from doing so.

A narrow assessment can overestimate the software’s value by assuming that faster paperwork will free beds sooner. It can also underestimate its value by counting only nurses’ time saved and overlooking the benefit to patients waiting for a bed.

**Understanding a larger system is not a commitment to changing it. It helps us judge what a smaller change is worth.**

## How far should we expand the boundary?

If broader boundaries can reveal important relationships, why not continually expand them?

Because understanding has a cost.

To investigate more dependencies, we need time to gather information and work through disagreements. Not every relationship affects the decision we are trying to make.

The objective is not to construct a complete representation of reality. It is to construct an adequate representation for a particular purpose.

Could something we have left out change our decision?

<style>
.essay-illustration{margin:2.4rem 0;color:#354d40}.essay-illustration svg{display:block;width:100%;height:auto;max-height:340px;margin:auto}.essay-illustration figcaption{max-width:36rem;margin:.8rem auto 0;font-family:'DM Sans',sans-serif;font-size:.85rem;line-height:1.5;text-align:center;color:#526357}.essay-illustration svg text{font-family:'DM Sans',sans-serif}
</style>
<figure class="essay-illustration" id="expand-boundary-figure" aria-label="Following a consequential connection">
<svg viewBox="0 0 680 300" role="img" aria-labelledby="branch-title branch-desc">
<title id="branch-title">Where should we look next?</title><desc id="branch-desc">Several paths extend from one decision. One path is highlighted toward a question that might change the decision. Other paths stay visible, and the highlighted path continues faintly beyond the question.</desc>
<g fill="none" stroke="#c4cbbd" stroke-width="2" stroke-linecap="round">
<path d="M127 154 C220 154 241 59 330 61 S443 39 522 47"/><path d="M330 61 Q367 87 410 94"/>
<path d="M127 154 C213 171 256 238 345 240 S463 263 531 247"/><path d="M345 240 Q385 202 447 202"/>
<path d="M127 154 C215 143 276 143 352 139 S455 123 535 141"/>
<path d="M352 139 Q398 169 459 174"/>
</g>
<g fill="#e8ebdf" stroke="#bac5b4" stroke-width="1.5"><circle cx="330" cy="61" r="6"/><circle cx="410" cy="94" r="5"/><circle cx="522" cy="47" r="5"/><circle cx="345" cy="240" r="6"/><circle cx="447" cy="202" r="5"/><circle cx="531" cy="247" r="5"/><circle cx="459" cy="174" r="5"/><circle cx="535" cy="141" r="5"/></g>
<path d="M127 154 C215 143 276 143 352 139" fill="none" stroke="#52724e" stroke-width="4" stroke-linecap="round"/>
<circle cx="352" cy="139" r="23" fill="#e5ead9"/><circle cx="352" cy="139" r="8" fill="#a99151"/>
<path d="M326 115 Q352 101 376 116 M376 163 Q350 178 327 163" stroke="#a99151" stroke-width="1.5" fill="none"/>
<circle cx="127" cy="154" r="12" fill="#52724e"/>
<text x="80" y="193" font-size="16" fill="#42654e">Our decision</text>

<text x="257" y="286" font-size="15" fill="#715d33">Could this change our answer?</text>
</svg>
<figcaption><strong>Figure 5.</strong> Follow the connections that could change the decision. We do not have to follow every path.</figcaption>
</figure>

If a plausible downstream consequence, upstream dependency, or excluded stakeholder could materially change our assessment, investigating it may be worthwhile.

If additional understanding is unlikely to change the decision, further investigation may have diminishing value.

We should also ask people affected by the proposed change what our assessment might have missed, especially those we have not yet consulted.

This is not a precise stopping rule. We cannot always anticipate the significance of what we have excluded. Nevertheless, it provides a direction: expand the boundary where the uncertainty is consequential, rather than expanding it indiscriminately.

Moreover, the purpose of the inquiry may itself evolve. Discovering an unexpected relationship can lead us to reconsider not only the boundary but also the original question.

We may need to revise the problem as we investigate possible solutions.

## The boundary as a decision

We often accept the scope of a problem as it is presented to us.

A department reports an inefficiency. A customer requests a feature. A performance metric reveals an undesirable result. Each provides a legitimate perspective, but none necessarily establishes the appropriate boundary for making a decision.

Artificial intelligence is reducing the implementation cost of certain kinds of software, making more interventions technically and economically feasible.

But the ability to solve more problems does not necessarily improve our ability to identify which problems are worth solving.

That requires understanding the relationships between an intervention and the outcomes that make it valuable.

Boundaries are necessary because we cannot understand everything. Their usefulness, however, depends on what we are trying to understand.

Before asking how to solve a problem, it may therefore be worth examining a decision we have often already made without realizing it: where the problem begins and where it ends.

⸻

## References

* Donella H. Meadows. [Thinking in Systems: A Primer](https://www.gc.soton.ac.uk/files/2015/01/Thinking-in-Systems-A-Primer-Donella-H.-Meadows-112-127.pdf) (2008). Chapter 4: Why Systems Surprise Us. Complexity quotation: p. 95; opening quotation: p. 97.
* Werner Ulrich. [A Mini-Primer of Boundary Critique](https://wulrich.com/boundary_critique.html).

[^boundaries]: In [Problems at the Boundary](https://pablohl.github.io/posts/problems-at-the-boundary/), I explored what specialists can miss between their areas of expertise. [Crossing Boundaries](https://pablohl.github.io/posts/crossing-boundaries/) considers how much we need to learn about another field to recognize those gaps. Here, the question is how we choose the boundary of the problem itself.
