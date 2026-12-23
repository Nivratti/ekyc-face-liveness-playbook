# Where it fits in eKYC

Remote onboarding is a chain of checks. Liveness sits between the selfie and the face match. Until a live person is confirmed, a good match means little.

<ol class="pb-flow pb-flow--numbered pb-flow--six" markdown>
<li markdown="span"><strong>ID capture</strong>Photograph the document, front and back.</li>
<li markdown="span"><strong>Document check</strong>Read the data. Look for tampering, copies and screens.</li>
<li markdown="span"><strong>Selfie and quality</strong>Guide the person until the image is usable.</li>
<li class="pb-flow__accent" markdown="span"><strong>Liveness</strong>Real person, spoof or not sure?</li>
<li markdown="span"><strong>Face match</strong>Compare the same selfie with the ID photo.</li>
<li markdown="span"><strong>Screening and decision</strong>Sanctions, fraud signals and your policy.</li>
</ol>

## Every gate has an exit

Decide in advance where a failed check leads. Most weak flows fail here, not in the model.

<ol class="pb-gates" markdown>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Is the image usable?</strong>One face, sharp, well lit, large enough.</div><div class="pb-exit pb-exit--warn" markdown="span">No: say what to change and take a new photo</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Is it a real person?</strong>Liveness and injection signals together.</div><div class="pb-exit pb-exit--bad" markdown="span">Spoof: stop, record the case, alert the fraud team</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Is it the same person?</strong>The checked selfie against the ID photo.</div><div class="pb-exit pb-exit--bad" markdown="span">No: refuse, or review when the ID photo is old</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Do the other signals agree?</strong>Document, device, sanctions, history.</div><div class="pb-exit pb-exit--info" markdown="span">Mixed: send to a trained reviewer</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Approve</strong>Only when every check returned an answer.</div><div class="pb-exit pb-exit--ok" markdown="span">Open the account and keep the audit record</div></li>
</ol>

## Three ways to order the checks

| Order | How it works | Choose it when |
|---|---|---|
| One after the other | Quality, then liveness, then face match | You start out. It is the easiest to explain and debug. |
| Side by side | Liveness and face match run at the same time | Every second counts. Wait for both results before you decide. |
| Step up | A passive check for everybody, a challenge only when it is unsure | You want little friction and can operate a second path |

## Rules that keep the chain closed

- **One session.** Tie every step to one short-lived session on your server. A result from yesterday, or from another session, is worth nothing.
- **One image.** Send the *same* selfie to liveness, deepfake detection and face match. With a different image per check, an attacker can pass each one with another picture.
- **Decide on the server.** Treat everything the app reports as a hint.
- **An error is not a pass.** A timeout, a crash or a missing answer stops the flow.
- **Same strength everywhere.** Attackers pick the easiest door. A manual fallback must be as strict as the automatic path.

## When a step fails

| What happened | What to do |
|---|---|
| Blurry, dark or cropped image | Ask for a new photo with one clear instruction |
| Liveness says spoof | End the session. Do not explain which signal gave it away. |
| Liveness is unsure | One guided retry or a challenge, then review |
| A genuine person keeps failing | Offer an assisted route of the same strength |
| Face does not match | Refuse, or review if the document is many years old |
| The service does not answer | Retry a few times with a delay, then hold the case |

[Decisions and retries](../build/decisions.md) turns this into score bands and limits.

<div class="pb-next" markdown>
[Compare the methods](methods.md)
[Plan the architecture](../build/architecture.md)
[See typical use cases](../planning/use-cases.md)
</div>
