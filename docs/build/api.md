# API design

Three rules prevent most integration bugs: success is not the same as live, every error has a code, and scores stay on the server.

## Request

```http
POST /v1/liveness HTTP/1.1
X-API-Key: <only on your backend>
Content-Type: multipart/form-data

image       = original JPEG from the camera
session_id  = 8f2d6b70-2be4-4fc2-88a5-6a9c2f6b2a12
channel     = android
```

## A decision

<div class="pb-annotated" markdown>

```json
{
  "request_id": "9f1c2e7a4b6d",
  "success": true,
  "liveness": {
    "label": "live",
    "score": 91.4
  },
  "versions": {
    "model": "2026.11",
    "policy": "onboarding-7"
  },
  "error": null
}
```

<ol class="pb-legend">
<li><code>request_id</code> finds this check in every log.</li>
<li><code>success</code> means that a decision was made. It does <strong>not</strong> mean live.</li>
<li><code>label</code> is <code>live</code> or <code>spoof</code>. Use it to branch.</li>
<li><code>score</code> runs from 0 to 100, higher is more likely live. For your backend only.</li>
<li><code>versions</code> tell you later why the answer was given.</li>
<li><code>error</code> is <code>null</code> when there is a decision.</li>
</ol>

</div>

## No decision

<div class="pb-annotated" markdown>

```json
{
  "request_id": "5b0e7d1c9a34",
  "success": false,
  "liveness": null,
  "error": {
    "code": "FACE_TOO_SMALL",
    "message": "The face is too small for a reliable decision.",
    "action": "Move closer and take a new photo.",
    "retryable": true
  }
}
```

<ol class="pb-legend">
<li><code>liveness</code> is <code>null</code>. There is no hidden default.</li>
<li><code>code</code> never changes its meaning. Branch on it.</li>
<li><code>message</code> is for your logs.</li>
<li><code>action</code> is a hint that you can translate for the person.</li>
<li><code>retryable</code> says whether a new attempt can help.</li>
</ol>

</div>

## What each status means

| Status | Meaning | Your backend |
|---|---|---|
| 200, `live` | A decision | Continue with the next check |
| 200, `spoof` | A decision, not an error | Stop or review. Do not repeat it as a failed upload. |
| 400, 413, 415 | Wrong request, too large, wrong format | Fix the client |
| 401, 403 | Wrong or missing key | Alert your team |
| 422 | The image cannot be judged | Ask for a new photo and say what to change |
| 429 | Too many requests | Wait as long as the answer says |
| 500, 503, timeout | No answer | Retry with a growing delay, then hold the case |

!!! danger "No answer is never a pass"
    If your flow continues after an error, an attacker only has to cause an error.

## What the app may know

```json
{ "result": "retry", "hint": "MOVE_CLOSER", "attempts_left": 1 }
```

The app gets `pass`, `retry` or `refer`, and one hint about image quality. Do not send the score, the label or the check that failed. Attackers use them to improve.

## Rules that age well

- Treat an unknown label or code as unresolved, never as live.
- Add fields, but do not rename or remove them inside one API version.
- Accept a repeated request with the same ID once, and return the first answer.
- Return the model and policy version with every decision.
- Set a timeout on both sides, and make the client's longer than the server's.

## What to record for every check

| Record | Why |
|---|---|
| Request ID, session ID, time | Find and connect the steps |
| Label, score, quality values | Explain and analyse the decision |
| Model, policy, app and system version | Find what changed |
| Phone model, channel, attempt number | Compare groups |
| Injection and device signals | Link attacks |
| Time per step | Find slow parts |

Images are personal data. Decide separately [whether to keep them](../standards/privacy.md).

A complete example of this style is the [Face Liveness REST API](https://nivratti.github.io/face-liveness-docs/response/).

<div class="pb-next" markdown>
[Decisions and retries](decisions.md)
[Security hardening](security.md)
</div>
