---
title: "The Boundary of the Problem"
date: 2026-12-08
draft: true
---

# The Boundary of the Problem

> There are no separate systems. The world is a continuum. Where to draw a boundary around a system depends on the purpose of the discussion—the questions we want to ask.
>
> — Donella Meadows, Thinking in Systems

When faced with a problem, we tend to direct our attention toward finding a solution. We gather information, identify constraints, compare alternatives, and attempt to determine which intervention would produce the best result.

Underlying this process is an assumption that often goes unquestioned: that the problem itself has been adequately defined.

But defining a problem requires making decisions about what belongs to it. We select certain activities, relationships, and consequences as relevant while leaving others outside our analysis.

These decisions establish the boundary of the problem. They influence not only the solutions we consider but also our understanding of what makes the problem worth solving.

## The necessity of boundaries

Our capacity to understand reality is limited. We cannot simultaneously account for every relationship, dependency, and consequence of an intervention.

We therefore introduce boundaries. We divide organizations into departments, software into components, and scientific inquiry into disciplines. By isolating parts of a system, we make them easier to understand.

But decomposition has a cost.

As Donella Meadows observes in Thinking in Systems, “The greatest complexities arise exactly at boundaries.”

Consider a software system composed of several independently tested components. Each may behave exactly as intended, yet their combination may produce unexpected behaviour. Understanding the components individually is insufficient when the phenomenon we are trying to explain arises from their interactions.

Some of the complexity we remove from our analysis of individual components reappears in the relationships between them.

<style>
.complexity-figure{margin:2.5rem 0;padding:1.5rem;border:1px solid #d6d8ce;border-radius:12px;background:#eeeee5;color:#293e36;font-family:'DM Sans',sans-serif}.complexity-figure *{box-sizing:border-box}.complexity-figure .cf-kicker{font-size:.72rem;text-transform:uppercase;letter-spacing:.12em;color:#52665b;margin:0 0 .5rem}.complexity-figure h3{font-family:'Source Serif 4',serif;font-size:1.55rem;line-height:1.2;margin:0 0 1.2rem}.cf-label{font-size:.72rem;text-transform:uppercase;letter-spacing:.08em;color:#52665b;margin-bottom:.7rem}.cf-isolated{display:grid;grid-template-columns:repeat(3,1fr);gap:.6rem}.cf-node{background:#faf9f3;border:1px solid #b7c8b8;border-radius:7px;padding:.8rem;text-align:center;font-size:.82rem;line-height:1.4}.cf-node strong{display:block;font-size:.9rem;margin-bottom:.3rem}.cf-node span{color:#52665b;font-size:.76rem}.cf-rule{font-size:.8rem;color:#52665b;line-height:1.5;margin:.8rem 0 1.3rem}.cf-system{padding:1rem;background:#faf9f3;border:1px solid #cdd6c8;border-radius:8px}.cf-flow{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;align-items:center;gap:.4rem}.cf-flow .cf-node{background:#e7eee4;padding:.75rem .3rem}.cf-arrow{font-size:1.25rem;color:#64836d}.cf-feedback{margin:.6rem 1rem 0;padding:.6rem .5rem;border:1px solid #b19766;border-top:0;border-radius:0 0 8px 8px;text-align:center;color:#77613a;font-size:.78rem;line-height:1.4}.cf-loop{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:.45rem;margin-top:1rem}.cf-loop span{padding:.4rem .55rem;border:1px solid #c5ad7d;background:#f4ecda;border-radius:5px;font-size:.8rem}.cf-loop b{font-weight:400;color:#77613a}.cf-loop-return{text-align:center;font-size:.78rem;line-height:1.5;color:#77613a;margin:.6rem 0}.cf-notes{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;margin-top:1rem}.cf-note{border-top:2px solid #b19766;padding-top:.6rem;font-size:.8rem;line-height:1.5}.cf-note strong{display:block;font-size:.85rem;margin-bottom:.2rem}.cf-result{margin-top:1rem;padding:.8rem;background:#eee7d7;border-radius:6px;font-size:.85rem;line-height:1.5}.complexity-figure figcaption{font-size:.82rem;line-height:1.5;color:#526357;margin-top:1rem;text-align:left}.complexity-figure figcaption strong{color:#354d40}@media(max-width:560px){.complexity-figure{padding:1rem}.cf-isolated{gap:.35rem}.cf-node{padding:.6rem .3rem}.cf-node strong{font-size:.8rem}.cf-flow{gap:.2rem}.cf-system{padding:.75rem}.cf-notes{grid-template-columns:1fr}}
</style>
<figure class="complexity-figure" id="complexity-figure" aria-labelledby="complexity-title">
<p class="cf-kicker">The necessity of boundaries</p>
<h3 id="complexity-title">Simple parts. Consequential connections.</h3>
<div class="cf-label">Viewed separately</div>
<div class="cf-isolated">
<div class="cf-node"><strong>Sender</strong><span>Sends a request.<br>Retries if it times out.</span></div>
<div class="cf-node"><strong>Processor</strong><span>Handles requests.<br>Returns a result.</span></div>
<div class="cf-node"><strong>Recorder</strong><span>Saves each result.<br>Confirms the write.</span></div>
</div>
<p class="cf-rule">Each component can pass its own tests and behave as specified.</p>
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
<figcaption><strong>Figure 1.</strong> An illustrative software system without coordinated retry handling. The behaviour depends on timing and feedback across component boundaries; inspecting the components separately does not establish how their combination behaves.</figcaption>
</figure>

The same mechanism that enables understanding can therefore limit it.

This does not make boundaries undesirable. They are indispensable instruments of reasoning. The question is whether the boundaries we introduce are appropriate for the questions we want to answer.

## From performance to value

Imagine a hospital where nurses spend considerable time manually transferring patient information between different systems.

The process is repetitive and prone to errors. A software system capable of automating it appears to be an obvious improvement.

Suppose the system reduces the time required to complete the task by 80 percent. Is this a significant improvement?

If our concern is the administrative workload of nurses, the time saved may be sufficient to justify the investment.

But suppose our objective is to improve the availability of hospital beds. We would then need to understand how the administrative task relates to the discharge process.

Perhaps delays in transferring information prevent patients from being discharged promptly. Reducing those delays could increase the availability of beds, allowing more patients to receive treatment.

Alternatively, patients might be waiting primarily for physicians to authorize discharge. Faster information processing would then have little influence on bed availability.

The technical performance of the solution is identical in both situations. Its contribution to the desired outcome is not.

<style>
.hospital-figure{margin:2.5rem 0;padding:1.5rem;border:1px solid #d6d8ce;border-radius:12px;background:#eeeee5;color:#293e36;font-family:'DM Sans',sans-serif}
.hospital-figure *{box-sizing:border-box}.hospital-figure .hf-kicker{font-size:.72rem;text-transform:uppercase;letter-spacing:.12em;color:#52665b;margin:0 0 .5rem}.hospital-figure h3{font-family:'Source Serif 4',serif;font-size:1.55rem;line-height:1.2;margin:0 0 1rem}.hf-intervention{padding:1rem;background:#dae6dc;border-radius:8px;font-size:.95rem;line-height:1.5;margin-bottom:1.2rem}.hf-intervention strong{display:block;color:#24563f;font-size:1.1rem}.hf-grid{display:grid;grid-template-columns:1fr 1fr;gap:1rem}.hf-case{background:#faf9f3;border:1px solid #d9dcd2;border-radius:8px;padding:1rem}.hf-case h4{font-size:1rem;line-height:1.4;margin:0 0 1rem;font-family:'DM Sans',sans-serif}.hf-case .hf-label{display:block;font-size:.7rem;text-transform:uppercase;letter-spacing:.09em;color:#697468;margin-bottom:.35rem}.hf-step{border:1px solid #d5d9d0;padding:.8rem;border-radius:6px;font-size:.9rem;line-height:1.4;background:#fffef9}.hf-step strong{display:block;margin-bottom:.25rem}.hf-step small{font-size:.8rem;display:block;color:#55685d}.hf-step.hf-faster{border-color:#91b19a;background:#edf4ec}.hf-step.hf-wait{border-color:#c5ad7d;background:#f4ecda}.hf-plus{text-align:center;color:#6c7c70;font-size:1.1rem;line-height:1.5}.hf-gate{border:1px solid #b8c5b7;border-top:0;border-radius:0 0 6px 6px;text-align:center;padding:.6rem .3rem;font-size:.75rem;line-height:1.4;margin:0 .5rem}.hf-shared{padding:.7rem 0 0;font-size:.85rem;color:#354d40;font-weight:600}.hf-arrow{text-align:center;color:#6c7c70;font-size:1.25rem;line-height:1.5}.hf-outcome{border-top:2px solid #668d73;margin-top:1rem;padding-top:.8rem;font-size:.9rem;line-height:1.5}.hf-outcome strong{display:block}.hf-case:last-child .hf-outcome{border-color:#b19766}.hospital-figure figcaption{font-size:.82rem;line-height:1.5;color:#526357;margin-top:1rem;text-align:left}.hospital-figure figcaption strong{color:#354d40}@media(max-width:560px){.hf-grid{grid-template-columns:1fr}.hospital-figure{padding:1rem}}
</style>
<figure class="hospital-figure" id="hospital-figure" aria-labelledby="hospital-figure-title">
<p class="hf-kicker">From performance to value</p>
<h3 id="hospital-figure-title">The same time saving. Different consequences.</h3>
<div class="hf-intervention"><strong>80% less time to transfer patient information</strong>The technical improvement is identical in both situations.</div>
<div class="hf-grid">
<section class="hf-case" aria-label="Information is the last prerequisite">
<h4><span class="hf-label">Situation A</span>Information is ready last</h4>
<div class="hf-step hf-faster"><strong>Information ready</strong><small>Automation brings this point forward</small></div>
<div class="hf-plus" aria-hidden="true">+</div>
<div class="hf-step"><strong>Authorization ready</strong><small>Already available</small></div>
<div class="hf-gate">Both prerequisites must be ready</div>
<div class="hf-arrow" aria-hidden="true">↓</div>
<div class="hf-step"><strong>Discharge can proceed sooner</strong><small>Assuming other discharge requirements are met</small></div>
<div class="hf-outcome"><strong>Bed may become available sooner</strong>The improvement can contribute to hospital capacity.</div>
</section>
<section class="hf-case" aria-label="Authorization is the last prerequisite">
<h4><span class="hf-label">Situation B</span>Authorization is ready last</h4>
<div class="hf-step hf-faster"><strong>Information ready</strong><small>Automation brings this point forward</small></div>
<div class="hf-plus" aria-hidden="true">+</div>
<div class="hf-step hf-wait"><strong>Authorization ready</strong><small>Still waiting for the physician</small></div>
<div class="hf-gate">Both prerequisites must be ready</div>
<div class="hf-arrow" aria-hidden="true">↓</div>
<div class="hf-step"><strong>Discharge still waits</strong><small>Authorization remains the limiting prerequisite</small></div>
<div class="hf-outcome"><strong>Little change in bed availability</strong>The task improves, but the limiting delay persists.</div>
</section>
</div>
<div class="hf-shared">Administrative time is saved in both situations.</div>
<figcaption><strong>Figure 2.</strong> The same prerequisites apply in both situations; what changes is which one is ready last. This simplified comparison illustrates a dependency, not a fixed clinical sequence or a quantified capacity gain.</figcaption>
</figure>

The narrower boundary is perfectly appropriate for evaluating the performance of the software. It is insufficient for evaluating its contribution to hospital capacity.

This distinction matters because we often use evidence obtained within one boundary to draw conclusions that require another.

We establish that an intervention improves a task and infer that it improves the system. But the second claim depends on relationships that the first assessment may have excluded.

## Facts, values, and boundaries

The systems thinker Werner Ulrich developed a more fundamental interpretation of this problem through his work on boundary critique.

Ulrich examines the interdependence between three elements: the facts we consider relevant, the values against which we evaluate an improvement, and the boundaries of our inquiry.

Consider a city introducing an automated system for managing traffic signals.

From the perspective of vehicle movement, the intervention might represent a clear improvement. Average travel times decrease, intersections become more efficient, and fewer vehicles remain stationary.

But suppose the system increases waiting times for pedestrians.

If pedestrians were excluded from the original assessment, their experience would not appear in the evidence used to evaluate the intervention. Including them introduces additional facts and potentially different criteria for success.

We are no longer simply acquiring more information about the same problem. We are reconsidering what constitutes an improvement.

This is an important implication of boundary critique: two people may agree on the observable facts and nevertheless disagree about whether an intervention is desirable. Their disagreement may arise from different judgments about whose interests and which consequences should be included.

Changing the boundary can also change the relevance of information we already possess. The existence of pedestrians was presumably known before the traffic system was introduced. What changed was whether their experience was considered relevant to the assessment.

Some failures of understanding, therefore, are not failures to acquire information. They are failures to establish the context in which existing information becomes meaningful.

## Understanding and intervention

If a problem belongs to a larger system, does solving it require intervening in that entire system?

Not necessarily.

For the practical question of where to intervene, I find it useful to distinguish three boundaries:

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
<div class="bf-direction"><b aria-hidden="true">↑</b><span>Assessing a proposed change can expose missing dependencies.</span></div>
</div>
<section class="bf-panel bf-intervention" aria-label="Boundary of intervention">
<h4>Intervention</h4><p class="bf-question">What do we intend to change?</p>
<div class="bf-example"><span>In the hospital example</span>Automate information transfer, if that change contributes to the outcome we value.</div>
</section>
<div class="bf-return"><b aria-hidden="true">↺</b><span><strong>Return to value:</strong> Does the proposed change improve the outcomes that matter? The answer may prompt us to revisit any of the three boundaries.</span></div>
<figcaption><strong>Figure 3.</strong> The scope of understanding can extend beyond the scope of intervention. Arrows show how the questions inform and revise one another, rather than a fixed sequence or a requirement that the boundaries nest.</figcaption>
</figure>

Returning to the hospital, we might need to understand the entire discharge process to determine whether automating a particular administrative task is worthwhile. Yet that investigation might lead us to conclude that changing only one task is sufficient.

It might equally lead us to conclude that the task is not worth automating.

A broader investigation can reveal opportunities that would otherwise remain invisible, but it can also eliminate opportunities whose apparent value does not survive a more complete analysis.

Both are useful outcomes.

Understanding a larger system is not a commitment to changing it. It is a means of identifying where an intervention would have meaningful consequences.

## How far should we expand the boundary?

If broader boundaries can reveal important relationships, why not continually expand them?

Because understanding has a cost.

Investigating additional dependencies requires time, information, and the reconciliation of different perspectives. Not every relationship is consequential to the decision we are trying to make.

The objective is not to construct a complete representation of reality. It is to construct an adequate representation for a particular purpose.

A useful consideration is whether our judgment is sensitive to what remains outside the boundary.

If a plausible downstream consequence, upstream dependency, or excluded stakeholder could materially change our assessment, investigating it may be worthwhile.

If additional understanding is unlikely to change the decision, further investigation may have diminishing value.

This judgment should also be tested from the perspective of people affected by the intervention, especially those absent from the original assessment.

This is not a precise stopping rule. We cannot always anticipate the significance of what we have excluded. Nevertheless, it provides a direction: expand the boundary where the uncertainty is consequential, rather than expanding it indiscriminately.

Moreover, the purpose of the inquiry may itself evolve. Discovering an unexpected relationship can lead us to reconsider not only the boundary but also the original question.

Problem formulation is therefore an iterative process rather than necessarily a preliminary step completed before problem-solving begins.

## The boundary as a decision

We frequently inherit the boundaries of problems from the circumstances in which we encounter them.

A department reports an inefficiency. A customer requests a feature. A performance metric reveals an undesirable result. Each provides a legitimate perspective, but none necessarily establishes the appropriate boundary for making a decision.

This becomes particularly important as our capacity to produce solutions increases. Artificial intelligence is reducing the implementation cost of certain kinds of software, making more interventions technically and economically feasible.

But the ability to solve more problems does not necessarily improve our ability to identify which problems are worth solving.

That requires understanding the relationships between an intervention and the outcomes that make it valuable.

Boundaries are necessary because we cannot understand everything. Their usefulness, however, depends on what we are trying to understand.

Before asking how to solve a problem, it may therefore be worth examining a decision we have often already made without realizing it: where the problem begins and where it ends.

⸻

## References

* Donella H. Meadows. [Thinking in Systems: A Primer](https://www.gc.soton.ac.uk/files/2015/01/Thinking-in-Systems-A-Primer-Donella-H.-Meadows-112-127.pdf) (2008). Chapter 4: Why Systems Surprise Us. Complexity quotation: p. 95; opening quotation: p. 97.
* Werner Ulrich. [A Mini-Primer of Boundary Critique](https://wulrich.com/boundary_critique.html).
