# Presentation attacks

The attacker shows something to the camera: paper, a screen or a mask. A liveness model is made for exactly these attacks.

<div class="pb-figs pb-figs--four" markdown>
<figure class="pb-fig" markdown>
![A hand holding a printed photo](../assets/images/present-print.svg){ width="200" height="240" }
<figcaption><strong>Flat print</strong>Paper texture, flat shape, visible edges.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A printed photo with holes in place of the eyes](../assets/images/attack-cutout.svg){ width="200" height="240" }
<figcaption><strong>Cut-out print</strong>Real eyes blink behind the paper.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![Two hands bending a printed photo](../assets/images/attack-bent.svg){ width="200" height="240" }
<figcaption><strong>Bent print</strong>Curved to imitate the shape of a head.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A phone that shows a face](../assets/images/present-screen.svg){ width="200" height="240" }
<figcaption><strong>Phone replay</strong>The face blinks and moves. Glare and frame can show.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A computer monitor that shows a face](../assets/images/attack-monitor.svg){ width="200" height="240" }
<figcaption><strong>Large screen</strong>Sharp, with the frame out of view. Often the hardest flat attack.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A person wearing a flat paper mask](../assets/images/attack-paper-mask.svg){ width="200" height="240" }
<figcaption><strong>Paper mask</strong>Worn on the face. Hard edges, still skin.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A person wearing a flexible mask with seams at the eyes and neck](../assets/images/attack-silicone-mask.svg){ width="200" height="240" }
<figcaption><strong>Silicone or latex mask</strong>Moves with the wearer. Seams, and skin that is too even.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A person wearing a rigid mask with print layers](../assets/images/attack-3d-mask.svg){ width="200" height="240" }
<figcaption><strong>Rigid 3D mask</strong>Right shape, wrong material, nothing moves.</figcaption>
</figure>
</div>

## What gives each one away

| Attack | Useful traces | What fools a weak model |
|---|---|---|
| Print | Ink dots, paper, flat depth, no reaction | Matte photo paper, good light, a little movement |
| Cut-out print | A seam round the eyes, skin that does not match | Looking at blinking only |
| Phone or tablet | Moiré, glare, frame, fingers | A bright, sharp screen a bit further away |
| Large screen | Moiré, light from behind, flat depth | A frame outside the picture |
| Paper mask | Edges, folds, still cheeks and mouth | A low-resolution camera |
| Silicone or latex | Seams at eyes and neck, no pulse, even skin | Poor light, a short clip |
| Rigid 3D mask | Material, no movement at all | Looking at depth only |

## Small changes matter

A model that stops glossy A4 prints can still accept matte photo paper. Test each variation on its own, and report the [worst one](../testing/metrics.md#report-the-worst-attack).

| Vary | Examples |
|---|---|
| Paper | Office paper, matte and glossy photo paper, poster size |
| Printer | Laser, inkjet, photo lab |
| Screen | LCD and OLED, phone to TV, low to full brightness |
| Distance | Frame visible, frame just outside the picture |
| Light | Daylight, office light, one lamp, dim room |
| Source photo | Fresh selfie, ID portrait, picture from social media |
| Camera | Cheap phone, good phone, webcam |
| Movement | On a stand, in the hand, tilted |

## When a part of the face is real

**Partial attacks** mix real and fake: printed eyes under real hair, or a print that covers only the lower face. A model that looks at the whole face at once can miss them. Models that judge small patches do better.

**Make-up and prosthetics** change a live person. Liveness passes, because the person is live. The [face match](../basics/what-is-liveness.md#why-a-face-match-is-not-enough) has to decide.

**A sleeping person** is live as well. Check that the eyes are open and looking at the camera.

## Where masks matter

Masks cost time and money. Plan for them where a single success is worth a lot: large transfers, privileged access, accounts of well-known people. For mass onboarding, make sure first that prints, screens and injection fail reliably.

<div class="pb-next" markdown>
[Injection attacks](injection.md)
[Plan the tests](../testing/test-plan.md)
[How spoofs are detected](../basics/signals.md)
</div>
