# Attacks on the model

Here the attacker studies the model itself: its answers, its weak spots, or the file inside your app.

| Attack | What the attacker does | What they need | Main controls |
|---|---|---|---|
| Score probing | Tries many images and keeps what raises the score | Scores and many attempts | Never return the score, limit attempts |
| Crafted noise | Changes pixels so slightly that people see nothing, but the decision flips | A way to send exact pixels, and a similar model | Injection checks, different models together |
| Printed pattern | Wears glasses or a patch with a special pattern | A similar model | Different models together, tests with accessories |
| Copying the model | Collects thousands of answers and trains a copy | Many requests | Limits per customer and device, alarms |
| Stealing the file | Takes the model out of the app | A copy of your app | Keep the deciding model on the server |
| Poisoned data | Gets wrong labels into your training data | A path into your data collection | Label review, tracked sources, a fixed test set |

## Fix these in order

<ol class="pb-gates" markdown>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Close injection</strong>Crafted pixels do not survive a real camera well.</div><div class="pb-exit pb-exit--info" markdown="span">[Injection checks](injection.md)</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Hide the score</strong>The app learns pass, retry or refuse. Nothing else.</div><div class="pb-exit pb-exit--info" markdown="span">[API design](../build/api.md)</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Limit attempts</strong>Per session, device, account and network.</div><div class="pb-exit pb-exit--info" markdown="span">[Decisions and retries](../build/decisions.md)</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Decide on the server</strong>Expect that every model in an app will leak.</div><div class="pb-exit pb-exit--info" markdown="span">[Architecture](../build/architecture.md)</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Combine different models</strong>Noise made for one rarely fools another in the same way.</div><div class="pb-exit pb-exit--info" markdown="span">[Score fusion](../models/fusion.md)</div></li>
</ol>

A virtual camera is much easier than anything on this page. If injection is still open, nobody needs to attack your model.

!!! warning "Blur and compression are not a defence"
    Adding noise, blur or JPEG compression in front of the model stops simple crafted noise. An attacker who knows about it can work around it[^grad]. It also removes the traces that your model needs.

## Signs that someone is probing

- Many attempts with small changes from one device or account
- Scores that climb slowly from one attempt to the next
- Images with the same person, crop and light, but different noise
- Requests that never come from your app version

[^grad]: Athalye, Carlini and Wagner, [Obfuscated Gradients Give a False Sense of Security](https://arxiv.org/abs/1802.00420), ICML 2018.

<div class="pb-next" markdown>
[Security hardening](../build/security.md)
[Red team](../testing/red-team.md)
</div>
