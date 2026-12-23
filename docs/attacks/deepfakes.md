# Deepfakes and generated faces

Software can swap, animate, invent or blend a face. For your defence it matters less how a fake was made than how it reaches you.

<div class="pb-figs pb-figs--four" markdown>
<figure class="pb-fig" markdown>
![A face with a different face area, marked by a dashed line](../assets/images/fake-swap.svg){ width="200" height="240" }
<figcaption><strong>Face swap</strong>Another face on a person. Also works live.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A head with faint copies turned to the left and right](../assets/images/fake-animated.svg){ width="200" height="240" }
<figcaption><strong>Animated photo</strong>One still photo starts to move and speak.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A face that is half built from coloured blocks](../assets/images/fake-generated.svg){ width="200" height="240" }
<figcaption><strong>Generated face</strong>A person who does not exist.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![Two faces blended into the photo on an ID card](../assets/images/fake-morph.svg){ width="200" height="240" }
<figcaption><strong>Blended photo (morph)</strong>Two people in one picture. Both match it.</figcaption>
</figure>
</div>

## The path decides the control

The same fake needs a different control on each path:

<div class="pb-grid-table" markdown>

| How it arrives | What you can detect | Main control |
|---|---|---|
| On a screen in front of the camera | The screen { .pb-c-ok } | [Liveness model](presentation.md) |
| Injected past the camera | The tampering, and sometimes the fake itself { .pb-c-warn } | [Injection checks](injection.md), then deepfake detection |
| Printed on the ID document | Nothing in the selfie { .pb-c-bad } | [Check the ID photo at its source](#a-blended-photo-on-the-id) |

</div>

A generated face cannot sit in front of your camera. It has to come on a screen or by injection.

## What a deepfake detector looks for

| Trace | Its limit |
|---|---|
| Edges where the new face meets the old one | Better tools blend better |
| Flicker between frames | Needs video, and compression hides it |
| Patterns left by the generator | A new tool leaves other patterns, or none |
| Light and reflections that do not agree | Hard to judge in a small selfie |
| Lips and voice out of step | Only with sound |
| A missing pulse | [No longer reliable](../basics/signals.md#light-and-pulse) |

Detectors learn from known tools. Use the result as one signal, retest when new tools appear, and measure false alarms on your own customers. Beauty filters of normal phones can look like a manipulation.

## A blended photo on the ID

In this attack the selfie is real. The attacker blends their own face with the owner's face and puts the result on a real, lost ID card. Then:

<ol class="pb-gates" markdown>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Liveness</strong>The attacker is a live person.</div><div class="pb-exit pb-exit--ok" markdown="span">Passes, correctly</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Face match</strong>The attacker looks like the blended photo.</div><div class="pb-exit pb-exit--ok" markdown="span">Passes, correctly</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>ID photo</strong>Is this the photo that the issuer stored?</div><div class="pb-exit pb-exit--bad" markdown="span">The only check that fails</div></li>
</ol>

What helps:

- Read the photo from the chip of a passport or eID card and verify its digital signature.
- Compare it with the issuer's database, where the law allows it.
- Look for a replaced photo with document forensics.
- Search for the same face under other names.
- Check lists of lost and stolen documents.

This has happened at scale. [Read the Hong Kong case](incidents.md#hong-kong-2025-faces-blended-into-id-photos).

## Checklist

- [ ] Liveness is tested against deepfake videos *shown on a screen*
- [ ] Injection checks are active on every channel
- [ ] A deepfake detector looks at the same image as liveness and face match
- [ ] The ID photo is checked at its source where possible
- [ ] The test set gets new tools at least every quarter

<div class="pb-next" markdown>
[Stop injection](injection.md)
[Real incidents](incidents.md)
[Combine the signals](../models/fusion.md)
</div>
