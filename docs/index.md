---
title: Face Liveness Playbook
hide: [navigation, toc]
---

<section class="pb-hero" markdown>
<div class="pb-hero__text" markdown>
<p class="pb-hero__eyebrow">Open playbook</p>
<h1>Face Liveness <span>Playbook</span></h1>
<p class="pb-hero__lead">Is a real person in front of the camera right now? How to answer that question in eKYC, from the first attack to daily operation, in plain English.</p>
<div class="pb-actions" markdown="span">
[Start with the basics](basics/what-is-liveness.md){ .md-button .md-button--primary }
[See the attack map](attacks/attack-map.md){ .md-button }
</div>
</div>
<figure class="pb-hero__art" markdown="span">![A printed photo, a phone screen and a mask are refused. A real person in front of the phone passes.](assets/images/hero.svg){ width="440" height="330" }</figure>
</section>

<ul class="pb-caps" aria-label="The playbook in five facts" markdown>
<li markdown="span"><strong>:lucide-scan-face: Presence, not identity</strong>Liveness shows that a person is there. Face match shows who it is.</li>
<li markdown="span"><strong>:lucide-split: Two ways in</strong>Attackers fool the camera, or they bypass it.</li>
<li markdown="span"><strong>:lucide-scale: Two errors</strong>Attacks that pass (APCER) and genuine people who are refused (BPCER).</li>
<li markdown="span"><strong>:lucide-list-checks: Three outcomes</strong>Pass, try again, or refuse and review. An error is never a pass.</li>
<li markdown="span"><strong>:lucide-refresh-cw: Never finished</strong>Attacks, phones and models change. Keep measuring.</li>
</ul>

<h2 class="pb-section-title" id="one-check">One check in a chain</h2>

<ol class="pb-flow pb-flow--numbered" markdown>
<li markdown="span"><strong>Capture</strong>The app takes a selfie and guides the person.</li>
<li markdown="span"><strong>Quality</strong>One sharp, well-lit face? If not, ask again.</li>
<li class="pb-flow__accent" markdown="span"><strong>Liveness</strong>A real person, or a photo, screen, mask or injected video?</li>
<li markdown="span"><strong>Face match</strong>The same person as on the ID document?</li>
<li markdown="span"><strong>Decision</strong>Your policy combines every signal.</li>
</ol>

<h2 class="pb-section-title" id="choose-your-path">Choose your path</h2>

<div class="pb-cards pb-cards--three" markdown>
[:lucide-compass: **I am new to this** <span>What liveness is, where it fits and which method to use.</span>](basics/what-is-liveness.md){ .pb-card }
[:lucide-briefcase: **Product and risk** <span>Use cases, decision rules and the business case.</span>](planning/use-cases.md){ .pb-card }
[:lucide-code-xml: **Backend and mobile** <span>Architecture, capture, API design and hardening.</span>](build/architecture.md){ .pb-card }
[:lucide-brain-circuit: **Machine learning** <span>Data, training, calibration, fusion and metrics.</span>](models/training.md){ .pb-card }
[:lucide-shield-alert: **Security and fraud** <span>Every attack type, the control that stops it, and red teaming.</span>](attacks/attack-map.md){ .pb-card }
[:lucide-stamp: **Compliance and procurement** <span>Standards, lab letters, regulations, privacy and vendor questions.</span>](standards/standards-map.md){ .pb-card }
</div>

<h2 class="pb-section-title" id="most-used">Most used pages</h2>

<div class="pb-cards" markdown>
[:lucide-table-2: **Which control stops which attack** <span>The coverage matrix.</span>](attacks/attack-map.md#which-control-stops-which-attack){ .pb-card }
[:lucide-sliders-horizontal: **Threshold explorer** <span>Move the threshold and watch both errors.</span>](testing/metrics.md#move-the-threshold){ .pb-card }
[:lucide-calculator: **How sure is a test?** <span>What 150 attacks can and cannot prove.</span>](testing/test-plan.md#how-many-attacks-are-enough){ .pb-card }
[:lucide-clipboard-check: **Go-live checklist** <span>What to settle before the first customer.</span>](operations/go-live.md){ .pb-card }
</div>

!!! note "Charts and numbers"
    Charts marked *simulated* show how something behaves. They are not results of any product. Facts about standards, laws and incidents name their source.

<h2 class="pb-section-title" id="related-docs">Related documentation</h2>

[Face Liveness API](https://nivratti.github.io/face-liveness-docs/) · [Face Recognition API](https://nivratti.github.io/face-recognition-docs/) · [Face Deepfake Detection API](https://nivratti.github.io/face-deepfake-detection-docs/) · [eKYC Encyclopedia](https://nivratti.github.io/ekyc-encyclopedia/)
