# Standards map

Standards describe how to define, test and report. None of them says that a product is good. Start with your question and find the document that answers it.

<p class="pb-checked">Checked in December 2026</p>

| Your question | Look at |
|---|---|
| What counts as an attack, and how are errors reported? | [ISO/IEC 30107](iso-30107.md) |
| Has a lab attacked this product with photos and masks? | [Lab tests and letters](lab-tests.md): iBeta, FIDO |
| Does it resist video that skips the camera? | [Injection testing](injection-testing.md): CEN/TS 18099, ISO/IEC 25456 (draft) |
| What does a strong identity check for a US government service need? | [NIST SP 800-63A-4](nist.md) |
| How good are algorithms in general? | [NIST FATE](nist.md#the-nist-algorithm-tests) |
| How do I test the *face match*? | ISO/IEC 19795-1, and 19795-10 for differences between groups |
| What does identity proofing for European trust services need? | ETSI TS 119 461 |
| What do my regulator and my data protection authority want? | [Regulations by region](regulations.md), [Privacy](privacy.md) |

## Three kinds of tests

They complete each other. One does not replace another.

<div class="pb-grid-table" markdown>

| | Attack in front of the camera | Injected image or video | Wrong person |
|---|---|---|---|
| ISO/IEC 30107-3, iBeta letter | Yes { .pb-c-ok } | No { .pb-c-bad } | Only if the whole system was tested { .pb-c-warn } |
| CEN/TS 18099 | No { .pb-c-bad } | Yes { .pb-c-ok } | No { .pb-c-bad } |
| FIDO Face Verification | Yes { .pb-c-ok } | Vendor describes its protection (draft of 2026) { .pb-c-warn } | Yes { .pb-c-ok } |
| ISO/IEC 19795, NIST FRTE | No { .pb-c-bad } | No { .pb-c-bad } | Yes { .pb-c-ok } |

</div>

## What happened when

<ol class="pb-timeline">
<li><time>2016, 2017</time><span>First editions of ISO/IEC 30107 parts 1 and 3: common words and rules for testing</span></li>
<li><time>2023</time><span>Second editions of both parts. NIST publishes its comparison of 82 PAD algorithms.</span></li>
<li><time>May 2024</time><span>FIDO starts its certification for remote face verification</span></li>
<li><time>Nov 2024</time><span>CEN/TS 18099, the first published specification for injection attack detection</span></li>
<li><time>June 2025</time><span>iBeta starts Level 3 tests with highly realistic masks</span></li>
<li><time>Mid-2025</time><span>NIST SP 800-63-4 is final. It asks for PAD <em>and</em> controls against injection.</span></li>
<li><time>2026</time><span>New edition of CEN/TS 18099. FIDO publishes a review draft with stricter attack limits.</span></li>
<li class="is-next"><time>Next</time><span>ISO/IEC 25456, the international standard for injection, is still a draft</span></li>
</ol>

## How to talk about standards correctly

| Often written | Correct |
|---|---|
| "ISO 30107 certified" | "Tested by [lab] in accordance with ISO/IEC 30107-3, Level 2, version 5.1, March 2026" |
| "iBeta certificate" | "iBeta confirmation letter" |
| "NIST approved" | "Took part in NIST FATE PAD in 2023". NIST approves nothing. |
| "Compliant with ISO 30107-3, so protected against deepfakes" | PAD tests do not cover injected deepfakes |
| "0% error rate" | "0 of 900 attacks accepted, 3% of genuine attempts refused" |

<div class="pb-next" markdown>
[ISO/IEC 30107](iso-30107.md)
[Lab tests](lab-tests.md)
[Regulations](regulations.md)
</div>
