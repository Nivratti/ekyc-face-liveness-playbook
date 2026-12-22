# Lab tests and letters

An independent lab attacks one version of a product and writes down what happened. That is valuable evidence, if you know what the letter covers.

<p class="pb-checked">Checked in December 2026</p>

## The three iBeta levels

iBeta is a test lab in the United States and the best known one for liveness. Its levels differ in the effort of the attacker.

<div class="pb-figs pb-figs--three" markdown>
<figure class="pb-fig" markdown>
![A hand holding a printed photo](../assets/images/present-print.svg){ width="200" height="240" }
<figcaption><strong>Level 1</strong>Simple things: prints, screens, paper masks</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A person wearing a rigid mask](../assets/images/attack-3d-mask.svg){ width="200" height="240" }
<figcaption><strong>Level 2</strong>Made with effort: 3D prints, resin and latex masks</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A person wearing a flexible mask](../assets/images/attack-silicone-mask.svg){ width="200" height="240" }
<figcaption><strong>Level 3</strong>Made by specialists: masks that look real from close up</figcaption>
</figure>
</div>

| | Level 1 | Level 2 | Level 3 |
|---|---|---|---|
| Time for the attacker | 8 hours for each person and attack type | 2 to 4 days | 7 days for each attack type |
| Experience | None | At least one earlier PAD test | 16 hours of research and ten or more earlier tests |
| Material | Up to 30 US dollars | Up to 300 US dollars | Not stated |
| Attacks that may pass | 0% | 1% | 5% |
| Genuine attempts that may be refused | 15% | 15% | 10% |

Source: [iBeta](https://www.ibeta.com/iso-30107-3-presentation-attack-detection-confirmation-letters/). iBeta says that it reviews the last row every six months, so check the current value. Level 3 [started in June 2025](https://www.biometricupdate.com/202506/ibetas-biometric-presentation-attack-detection-testing-levels-up), first for faces.

A higher level is a different test, not only a stricter one. If a product shows a Level 2 letter, ask for Level 1 as well.

## What a passed test proves

For Level 1, iBeta plans 150 attacks and 50 genuine attempts for each of six attack types. If none of 150 attacks passes, the true rate for that type can [still be up to 2%](../testing/test-plan.md#how-many-attacks-are-enough). That is a good result, but not zero.

iBeta itself says that a passed test is no certification of the product. The right name for the document is *confirmation letter*.

## How to read a letter

<ol class="pb-gates" markdown>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Is it your version?</strong>Name and version of the app, SDK and model</div><div class="pb-exit pb-exit--warn" markdown="span">Another version: ask what has changed since then</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Is it your platform?</strong>The phone models and system versions in the test</div><div class="pb-exit pb-exit--warn" markdown="span">One iPhone only: your Android and web users are not covered</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Which level, which attacks?</strong>Level 1 contains no resin or latex masks</div><div class="pb-exit pb-exit--info" markdown="span">Compare with your own [attack map](../attacks/attack-map.md)</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Liveness only or the whole system?</strong>With or without face match</div><div class="pb-exit pb-exit--info" markdown="span">The two results cannot be compared</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>How many genuine people were refused?</strong>Often in the report, not in the letter</div><div class="pb-exit pb-exit--warn" markdown="span">Close to 15%: too strict for real customers</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>How old is it?</strong>Screens, printers and phones get better</div><div class="pb-exit pb-exit--warn" markdown="span">Older than two years: ask for a new test</div></li>
</ol>

Check the letter on the website of the lab. A PDF from a sales team can be old or changed.

## What no PAD letter covers

- Injected images and video, including live face swaps
- Your threshold, if you change it
- Fairness between groups of people
- Your phones, your light, your fallback
- Anything that was changed after the test

## FIDO Face Verification

The FIDO Alliance [certifies complete solutions](https://fidoalliance.org/certification/identity-verification/face-verification/) that compare a selfie with an ID photo. The programme started in May 2024 and uses accredited labs and at least 10,000 tests for each product. It looks at liveness, face match and differences between groups together. This is a real certificate, for one version.

A [review draft from September 2026](https://fidoalliance.org/specs/biometric/requirements/Biometrics-Requirements-v5.0-rd02-20260901.pdf) allows at most 7% of attacks for each type and 4% over all types, measured for the whole system. It also asks vendors to describe their protection against injection. It is a draft and can still change.

## Prepare your own test

1. Attack your product yourself first, with more attempts than the lab will make. A failed lab test costs money and weeks.
2. Freeze the version. Any change after the test weakens the letter.
3. Decide which phones and which settings to submit. Use the settings of your real product.
4. Ask the lab about its accreditation for ISO/IEC 30107-3, for example by NVLAP in the United States.
5. Ask for price, duration and the rules for a second attempt in writing.
6. Plan the next test together with your release plan, not when a customer asks for it.

<div class="pb-next" markdown>
[Injection testing](injection-testing.md)
[Test plan](../testing/test-plan.md)
[Choose a vendor](../planning/vendors.md)
</div>
