# Train a liveness model

Training a model that passes your own test is easy. The hard part is a model that still works on a new phone, with a new printer, next year.

<ol class="pb-flow pb-flow--numbered" markdown>
<li markdown="span"><strong>Name the attacks</strong>From your [attack map](../attacks/attack-map.md)</li>
<li markdown="span"><strong>Collect</strong>[Varied data](data.md), split by person</li>
<li class="pb-flow__accent" markdown="span"><strong>Train</strong>One change at a time</li>
<li markdown="span"><strong>Calibrate</strong>[Scores and limits](calibration.md)</li>
<li markdown="span"><strong>Test on the unseen</strong>[New people, phones and attacks](../testing/test-plan.md)</li>
</ol>

## Decide what the model sees

The crop around the face decides which evidence is left.

<div class="pb-figs pb-figs--pair" markdown>
<figure class="pb-fig" markdown>
![A phone replay with a crop that contains only the face](../assets/images/crop-tight.svg){ width="200" height="240" }
<figcaption><strong>Tight crop</strong>Fine texture in high resolution. The phone is out of view.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![The same phone replay with a crop that includes the phone and the hand](../assets/images/crop-wide.svg){ width="200" height="240" }
<figcaption><strong>Wide crop</strong>The frame, the hand and the room are visible. Less detail in the face.</figcaption>
</figure>
</div>

Many systems use both and combine the two scores. Save the original image and the face position, so that you can cut any crop later.

## Teach more than a yes or no

With only the label *live* or *spoof*, a model takes the easiest shortcut it can find. A second task pushes it towards the real cause.

| Extra task | What the model learns |
|---|---|
| Predict depth | A real face has a relief, a print is flat[^depth] |
| Predict the frequency picture | Screens and prints have regular patterns |
| Name the attack type | Different attacks leave different traces |
| Judge small patches | Look everywhere, not only at one spot |

## Choose the size of the model

| Choice | Good for | Watch out |
|---|---|---|
| Small network | Phones, low cost, fast answers | Weaker on phones and attacks it has not seen |
| Large pre-trained network | Often better on unseen phones and attacks in published tests | Needs a server. Check the licence of the weights. |
| Several small networks | Different strengths, simple to replace one | More to test and to [combine](fusion.md) |
| Video network | Movement and pulse | Longer capture, larger upload |

Start with the simplest one that meets your targets. Better data usually helps more than a bigger network.

## Change images with care

Random changes (augmentation) make a model robust. The wrong ones teach it nonsense, because a spoof without its traces is still labelled *spoof*.

| Change | Advice |
|---|---|
| Mirror, small rotation, small shift | Safe |
| Brightness, contrast, colour | Moderate, like real cameras |
| JPEG and resizing | Only as strong as in your real capture path |
| Strong blur or noise | Avoid. It removes the evidence and keeps the label. |
| Pasting parts of one face into another | Only if the label follows the pasted part |

## Look for shortcuts

A model can be right for the wrong reason. Try these before you trust a good result:

- [ ] Cover the face and score only the background. The result should be close to guessing.
- [ ] Compare file types, sizes and compression of live and spoof images. They should be the same mix.
- [ ] Check that live and spoof images come from the same phones and rooms.
- [ ] Look at the 50 most confident errors with your own eyes.

If live photos came from one phone and spoofs from another, the model learned to recognise the phone.

## Run fair experiments

1. Write down the question and the expected result before you start.
2. Change one thing. Do not change the model, the data and the threshold together.
3. Use the same fixed test set for every run. Never tune on it.
4. Compare at the same refusal rate for genuine people, for example 2%, and not at the same threshold.
5. Report each attack type and the worst one. An average hides progress and damage.
6. Repeat with three random seeds. A small gain can be luck.
7. Keep the data version, code version and settings with every result.

The strictest test trains on your data and tests on a set that somebody else recorded. Expect a clearly worse number, and trust that number.

## Before a model moves on

- [ ] Better on the worst attack type, and not only on average
- [ ] No group of phones, light conditions or people became worse
- [ ] The same preprocessing in training and in production, checked with the same image
- [ ] Speed and memory measured on the real hardware
- [ ] Licences of data and pre-trained weights allow your use

## Read more

- [Deep Learning for Face Anti-Spoofing: A Survey](https://arxiv.org/abs/2106.14948), Yu and others. The best place to start.
- [Central Difference Convolutional Networks](https://openaccess.thecvf.com/content_CVPR_2020/papers/Yu_Searching_Central_Difference_Convolutional_Networks_for_Face_Anti-Spoofing_CVPR_2020_paper.pdf), CVPR 2020. Layers that keep fine texture.
- [Single-Side Domain Generalization](https://openaccess.thecvf.com/content_CVPR_2020/papers/Jia_Single-Side_Domain_Generalization_for_Face_Anti-Spoofing_CVPR_2020_paper.pdf), CVPR 2020. Training for unseen conditions.

[^depth]: Liu, Jourabloo and Liu, [Binary or Auxiliary Supervision](https://arxiv.org/abs/1803.11097), CVPR 2018.

<div class="pb-next" markdown>
[Data strategy](data.md)
[Calibration](calibration.md)
[Metrics](../testing/metrics.md)
</div>
