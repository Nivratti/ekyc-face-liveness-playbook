# Passive, active and hybrid

The three methods differ in one thing: what you ask the person to do.

<div class="pb-outcomes" markdown>
<div class="pb-outcome pb-outcome--info" markdown><div class="pb-outcome__title">Passive</div><span class="pb-outcome__meta">"Take a selfie."</span><p markdown="span">Fast and easy for everybody. Nothing random ties the image to this moment, so other controls must stop recordings.</p></div>
<div class="pb-outcome pb-outcome--info" markdown><div class="pb-outcome__title">Active</div><span class="pb-outcome__meta">"Turn your head to the left."</span><p markdown="span">A recording cannot know the request. It takes longer, more people give up, and some cannot do it.</p></div>
<div class="pb-outcome pb-outcome--info" markdown><div class="pb-outcome__title">Hybrid</div><span class="pb-outcome__meta">Selfie first, a request when needed</span><p markdown="span">Most people only take a selfie. You build, test and tune two paths.</p></div>
</div>

## How a hybrid check decides

A passive score splits people into three groups. Only the middle group sees a challenge.

<div class="pb-bands" style="--pb-bands: 4fr 3fr 3fr" markdown>
<div class="pb-band pb-band--bad" markdown="span"><span class="pb-band__range">0 to 40</span><strong>Refuse or review</strong>Clear signs of a spoof</div>
<div class="pb-band pb-band--warn" markdown="span"><span class="pb-band__range">40 to 70</span><strong>Ask for a challenge</strong>Not sure yet</div>
<div class="pb-band pb-band--ok" markdown="span"><span class="pb-band__range">70 to 100</span><strong>Continue</strong>Clear signs of a live person</div>
</div>

The numbers are examples. [Set yours from your own data](../models/calibration.md). High-risk actions can send everybody to the challenge.

## Compare them

| | Passive | Active | Hybrid |
|---|---|---|---|
| Time for the person | Shortest | Longest | Short for most |
| Accessibility | Best | Needs an alternative | Needs an alternative for the challenge |
| Printed photo or screen | Model | Model and response | Model and response |
| Recorded video, injected | Needs injection checks | A random request helps | Helps in challenged sessions |
| Live face swap, injected | Needs injection checks | Needs injection checks | Needs injection checks |
| Work to build and test | One path | One path with more screens | Two paths |

!!! warning "A challenge is not proof of a live person"
    Face swap software can run in real time. It copies the movements of the person who drives it, so it turns and smiles on request. [Injection checks](../attacks/injection.md) are what stops it.

## Common challenges

| Request | What it shows | What can defeat it | Who it can exclude |
|---|---|---|---|
| Turn or nod | A 3D head that reacts | Live face swap | People who cannot move their neck |
| Blink or smile | A face that reacts | Animated photo, cut-out photo | People with facial paralysis |
| Follow a dot | Eyes that react | Live face swap | People with low vision |
| Read random digits aloud | Lips and voice that react | Lip sync with a cloned voice | People who cannot speak or hear, noisy places |
| Coloured light from the screen | Skin that reflects this light, now | Bright daylight weakens it | Photosensitive people, if it flashes fast |

Keep coloured light below three flashes per second.

## Rules for a good challenge

- Choose the request at random, on the server.
- Tie it to the session and let it expire quickly.
- Ask for one or two things. Every extra request costs customers.
- Check the action, the timing and that the same face stays in view from start to end.
- Offer another route of the same strength to people who cannot do it.

## Extra sensors

| Sensor | What it adds | Where you find it |
|---|---|---|
| Structured light (depth) | Real 3D shape, so flat pictures fail | iPhones and iPads with Face ID. Rare on Android. |
| Time of flight (depth) | Distance for every pixel | Mostly on rear cameras, so of little use for selfies |
| Near-infrared camera | Skin, paper and screens look different | Kiosks, cash machines, laptops with face login |

A public onboarding flow has to work with a normal front camera. Use extra sensors as a bonus on phones and as a requirement only on hardware you choose yourself, such as a kiosk. Browsers give you none of them.

!!! tip "Face ID is not onboarding liveness"
    Face ID and fingerprint unlock show that the person who enrolled on this phone is there. Your app gets a yes or no, not an image, so you cannot compare it with an ID document.

## Which one to start with

| Situation | Start with |
|---|---|
| Onboarding in a mobile app | Hybrid, with app and device integrity checks |
| Onboarding in a browser | Passive plus coloured light or a challenge, and strict injection checks |
| Account recovery, high-value transfer | Hybrid with a wide middle band, and a match with the enrolled face |
| Kiosk or cash machine | Passive with a near-infrared camera |
| Video call with an agent | Passive in the background while the agent asks for random actions |

<div class="pb-next" markdown>
[How spoofs are detected](signals.md)
[Set the bands](../build/decisions.md)
[Stop injection](../attacks/injection.md)
</div>
