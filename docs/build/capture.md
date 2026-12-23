# Capture and quality

A model can only judge what the camera delivers. Good capture is the cheapest way to fewer errors.

## Frame the face

<div class="pb-figs pb-figs--three" markdown>
<figure class="pb-fig" markdown>
![One face centred inside the guide](../assets/images/frame-good.svg){ width="200" height="240" }
<figcaption><strong><span class="pb-dot pb-dot--ok"></span>Good</strong>One face, fully visible, with space around it.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A face that is small and far from the camera](../assets/images/frame-small.svg){ width="200" height="240" }
<figcaption><strong><span class="pb-dot pb-dot--bad"></span>Too small</strong>"Move closer."</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A face so close that it fills the frame](../assets/images/frame-large.svg){ width="200" height="240" }
<figcaption><strong><span class="pb-dot pb-dot--bad"></span>Too large</strong>"Move back a little."</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A face partly outside the frame](../assets/images/frame-outside.svg){ width="200" height="240" }
<figcaption><strong><span class="pb-dot pb-dot--bad"></span>Partly outside</strong>"Centre your face."</figcaption>
</figure>
<figure class="pb-fig" markdown>
![Two people in the frame](../assets/images/frame-multiple.svg){ width="200" height="240" }
<figcaption><strong><span class="pb-dot pb-dot--bad"></span>Several faces</strong>"Only you should be in the picture."</figcaption>
</figure>
<figure class="pb-fig" markdown>
![An empty frame](../assets/images/frame-none.svg){ width="200" height="240" }
<figcaption><strong><span class="pb-dot pb-dot--bad"></span>No face</strong>"Hold the phone at eye level."</figcaption>
</figure>
</div>

## Check the pose

<div class="pb-figs pb-figs--three" markdown>
<figure class="pb-fig" markdown>
![A head turned to one side](../assets/images/pose-yaw.svg){ width="200" height="240" }
<figcaption><strong>Yaw</strong>Turned to the left or right</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A head tilted back](../assets/images/pose-pitch.svg){ width="200" height="240" }
<figcaption><strong>Pitch</strong>Looking up or down</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A head tilted towards one shoulder](../assets/images/pose-roll.svg){ width="200" height="240" }
<figcaption><strong>Roll</strong>Tilted towards a shoulder</figcaption>
</figure>
</div>

## Quality checks to start with

| Check | Starting point | Message |
|---|---|---|
| Faces | Exactly one | "Only you should be in the picture." |
| Size | About 90 pixels or more between the eyes | "Move closer." |
| Position | The whole head, with space around it | "Centre your face." |
| Sharpness | Set it on your own images. The value depends on image size and camera. | "Hold still." |
| Light | Not dark, not washed out, both sides similar | "Turn towards the light." |
| Pose | Within about 15 to 20 degrees each way | "Look straight at the camera." |
| Free face | Eyes, nose and mouth visible | "Please take off your sunglasses." |

These are starting points, not limits from a standard. Plot your error rates against each value and choose the point where errors begin to rise. Too strict is a problem too: every extra rule sends genuine people away.

## Keep the evidence

Liveness models look at fine detail. These steps destroy it:

| Avoid | Do instead |
|---|---|
| Beauty and skin smoothing filters | Switch them off, and test on phones that apply them by default |
| Shrinking the image in the app | Send the original, or a crop with a wide margin |
| Strong or repeated JPEG compression | Save once with high quality |
| A crop that is tight around the face | Keep the surroundings. Screen edges and fingers are evidence. |
| Screenshots, gallery uploads, messenger images | Allow live capture only |
| Digital zoom, portrait blur, stickers | Use the plain camera image |
| The first frames after the camera starts | Wait up to a second until light and focus are stable |

If you change anything in this chain, test the model again. A new camera library can move all scores.

## Guide the person

- Show one instruction at a time, large and near the face.
- Use words and shape as well as colour. Not everybody sees red and green.
- Take the photo by itself as soon as all checks pass.
- After two failed tries, show a picture of what a good photo looks like.
- Support screen readers and voice prompts, and do not add time pressure.

| Instead of | Say |
|---|---|
| "Verification failed" | "The picture is too dark. Turn towards a window." |
| "Error 102" | "We could not see your whole face. Move back a little." |
| "Spoof detected" | "We could not complete this check. Here is how to continue." |

The last one matters. Never tell an attacker which signal gave them away, and never accuse a customer.

## People who need more room

| Situation | What to do |
|---|---|
| Glasses | Accept them. Ask for a new photo only when glare hides the eyes. |
| Sunglasses, face mask | Ask the person to take them off. |
| Head covering that leaves the face free | Accept it. |
| Face fully covered for religious reasons | Offer a private or assisted route. |
| Shaking hands, low vision, facial paralysis | No challenge, automatic capture, help from an agent. |

## If you need video

Two to five seconds at 720p and 15 to 30 frames per second are enough for most challenges. Check for dropped frames, and remember the [upload time](architecture.md#plan-the-waiting-time).

<div class="pb-next" markdown>
[Devices and browsers](devices.md)
[Decisions and retries](decisions.md)
[Fairness](../testing/fairness.md)
</div>
