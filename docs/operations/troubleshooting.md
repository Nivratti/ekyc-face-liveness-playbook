# Troubleshooting

Something looks wrong in production. Find out *where* it happens before you ask *why*.

<ol class="pb-gates" markdown>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Did something change?</strong>App, model, limits, SDK, phone system, vendor</div><div class="pb-exit pb-exit--warn" markdown="span">Yes: go back to the last good version first</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Is it everywhere?</strong>Compare channel, phone model, app version, region</div><div class="pb-exit pb-exit--info" markdown="span">One group only: the cause is in the capture or the phone</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Are the images good?</strong>Look at twenty of them</div><div class="pb-exit pb-exit--info" markdown="span">Dark, blurred, cropped: fix the capture</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Are the scores different?</strong>Send the same saved image again</div><div class="pb-exit pb-exit--info" markdown="span">Different score: model or preprocessing changed</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Is somebody attacking?</strong>Shared devices, faces, backgrounds, times</div><div class="pb-exit pb-exit--bad" markdown="span">Yes: [incident response](incident-response.md)</div></li>
</ol>

## Genuine people are refused

| Symptom | Check first | Usual fix |
|---|---|---|
| Many retries since a release | Quality reasons before and after | Undo the camera change |
| Refusals in the evening | Light on the face | Clearer message, brighter screen |
| One phone brand only | Beauty filter, mirrored or rotated image | Turn the filter off, correct the rotation |
| Web worse than app | Webcam size, browser, compression | Ask for a larger image, move people to the phone |
| Older people give up | Challenge, text size, time limit | Automatic capture, no challenge |
| A few people fail every time | Their images, with their permission | Assisted route, add cases to the test set |

## Attacks pass

| Symptom | Check first | Usual fix |
|---|---|---|
| One attack type passes | Was it in the training and test data? | Stricter limit now, new data later |
| It passes only on the web | Virtual camera, missing session check | Injection controls, stricter web limits |
| It passes after several attempts | Attempt number, hints in the messages | Fewer attempts, neutral messages |
| It passes through the fallback | Who approved it, and with which evidence | Same strength in the fallback |
| It passes with good scores and odd device data | Injection | [Harden the capture path](../build/security.md) |

## Scores look strange

| Symptom | Check first | Usual fix |
|---|---|---|
| Same image, different score on phone and server | Colour order, resizing, crop, compression | One shared preprocessing, tested with fixed images |
| All scores moved | New bundle, or a new camera library | Go back, calibrate again |
| Scores jump between attempts | Movement, focus, first frames | Wait for focus, use the best of several frames |
| Two models disagree more often | Which one moved | Calibration of that model |
| Nearly all scores are 0 or 100 | A model that is too sure of itself | [Calibration](../models/calibration.md) |

## Technical problems

| Symptom | Check first | Usual fix |
|---|---|---|
| Camera does not start | Permission, another app, browser inside another app | Explain the permission, open the normal browser |
| "No face" on good photos | Image rotation (EXIF) | Turn the image before detection |
| Slow for some people | Upload time against model time | Smaller photo, region closer to the person |
| Errors that customers see as "refused" | Status codes in the app | Separate "no decision" from "refused" |
| Everything passes since yesterday | Errors that count as a pass | Stop. Treat it as an incident. |

## What to send to the next team

- [ ] Request IDs of three bad cases and one good case
- [ ] Channel, phone, system, app, model and policy version
- [ ] Time of the first case, and what changed that day
- [ ] What you already tried

<div class="pb-next" markdown>
[Error analysis](../testing/error-analysis.md)
[Monitoring](monitoring.md)
[Rollout](rollout.md#practise-the-way-back)
</div>
