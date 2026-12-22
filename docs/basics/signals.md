# How spoofs are detected

A spoof is a copy, and copying leaves traces. Models learn these traces from examples. These are the main ones, in pictures.

## Surface

<div class="pb-figs pb-figs--wide" markdown>
<figure class="pb-fig" markdown>
![Magnified skin with irregular pores and fine lines](../assets/images/signal-skin.svg){ width="200" height="240" }
<figcaption><strong>Skin</strong>Irregular pores, fine lines and soft light.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![Magnified print made of small coloured dots](../assets/images/signal-print.svg){ width="200" height="240" }
<figcaption><strong>Print</strong>Small ink dots and paper fibres.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![Magnified screen made of red, green and blue stripes](../assets/images/signal-screen.svg){ width="200" height="240" }
<figcaption><strong>Screen</strong>A regular grid of red, green and blue.</figcaption>
</figure>
</div>

## Hidden patterns

A screen is a regular grid. When a camera photographs it, the two grids disturb each other and leave a faint pattern (moiré). The eye hardly notices it. A frequency view turns the pattern into bright dots.

<div class="pb-figs pb-figs--four" markdown>
<figure class="pb-fig" markdown>
![A skin-coloured texture without a pattern](../assets/images/freq-real.png){ width="240" height="240" }
<figcaption><strong>Natural texture</strong></figcaption>
</figure>
<figure class="pb-fig" markdown>
![Frequency view with one smooth glow in the middle](../assets/images/freq-real-spectrum.png){ width="240" height="240" }
<figcaption><strong>Its frequency view</strong>One smooth glow.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![The same texture with a fine regular grid](../assets/images/freq-screen.png){ width="240" height="240" }
<figcaption><strong>Shown on a screen</strong></figcaption>
</figure>
<figure class="pb-fig" markdown>
![Frequency view with four groups of bright dots around the glow](../assets/images/freq-screen-spectrum.png){ width="240" height="240" }
<figcaption><strong>Its frequency view</strong>Bright dots from the grid.</figcaption>
</figure>
</div>

The images are computed from an artificial texture. Resizing and strong compression erase such patterns, which is why [capture settings](../build/capture.md#keep-the-evidence) matter so much.

## Shape

<div class="pb-figs pb-figs--pair" markdown>
<figure class="pb-fig" markdown>
![Depth map of a face: the nose is bright, the edges are dark](../assets/images/signal-depth-live.svg){ width="200" height="240" }
<figcaption><strong>Real face</strong>The nose is closer to the camera than the ears.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![Depth map of a sheet of paper: one even colour](../assets/images/signal-depth-flat.svg){ width="200" height="240" }
<figcaption><strong>Photo or screen</strong>Every point is equally far away.</figcaption>
</figure>
</div>

A normal camera cannot measure depth, but a model can learn to estimate it. Training a model to predict a relief for real faces and a flat map for spoofs is a well-known method[^depth]. It does not help against masks, because a mask has a relief too.

## Light and pulse

<div class="pb-figs pb-figs--pair" markdown>
<figure class="pb-fig" markdown>
![Coloured light from a phone falls on a face](../assets/images/signal-light.svg){ width="200" height="240" }
<figcaption><strong>Light response</strong>The screen shows random colours. Real skin reflects them in the right order.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A face above a pulse curve](../assets/images/signal-pulse.svg){ width="200" height="240" }
<figcaption><strong>Pulse (rPPG)</strong>Every heartbeat changes the skin colour a little.</figcaption>
</figure>
</div>

!!! warning "A pulse no longer proves a real video"
    Older guides call the pulse impossible to fake. A 2025 study found that high-quality deepfakes carry the heartbeat of the video that drives them[^pulse]. The pulse still helps against masks and printed photos, if you have several seconds of steady video.

## What each signal can and cannot do

| Signal | Strong against | Weak when |
|---|---|---|
| Surface texture | Prints, simple screens | The image is blurred, resized, compressed or beautified |
| Frequency pattern | Screens, printed dots | The screen is very sharp or far away |
| Depth | Flat pictures | The attack is a mask |
| Motion and response | Still pictures, recordings | The attack is a live face swap |
| Light response | Recordings, flat pictures | The surroundings are bright |
| Pulse | Masks, still pictures | The clip is short, dark or shaky |
| Edges, frames, fingers | Careless attacks | The attacker frames the picture well |
| Device and stream data | Injection | Only the image is available |

The last row is the important one. An injected video can be a clean recording of a real face with none of the traces above.

## Why good models fail in the field

A model learns the traces in its training data. A new phone, a new kind of screen or another light can look different enough to break it. This is called domain shift, and it is the main open problem in this field.

- Test on phones and attacks the model has never seen.
- Combine signals that fail in different ways. See [score fusion](../models/fusion.md).
- Watch the scores after launch. See [monitoring](../operations/monitoring.md).

[^depth]: Liu, Jourabloo and Liu, [Learning Deep Models for Face Anti-Spoofing: Binary or Auxiliary Supervision](https://arxiv.org/abs/1803.11097), CVPR 2018.
[^pulse]: Seibold and others, [High-quality deepfakes have a heart!](https://www.frontiersin.org/articles/10.3389/fimag.2025.1504551/full), Frontiers in Imaging, 2025.

<div class="pb-next" markdown>
[Train a model](../models/training.md)
[See the attacks](../attacks/presentation.md)
</div>
