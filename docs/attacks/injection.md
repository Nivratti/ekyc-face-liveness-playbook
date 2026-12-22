# Injection attacks

The attacker shows nothing to your camera. Software delivers a prepared image or video as if the camera had taken it.

<div class="pb-figs pb-figs--two" markdown>
<figure class="pb-fig" markdown>
![A person, a camera and an app connected by arrows](../assets/images/path-normal.svg){ width="420" height="220" }
<figcaption><strong><span class="pb-dot pb-dot--ok"></span>Normal capture</strong>What the app sees has passed through a real camera.</figcaption>
</figure>
<figure class="pb-fig" markdown>
![A video file goes straight to the app and skips the camera](../assets/images/path-injected.svg){ width="420" height="220" }
<figcaption><strong><span class="pb-dot pb-dot--bad"></span>Injection</strong>A file or a live face swap goes straight to the app.</figcaption>
</figure>
</div>

An injected video can be a perfect recording of a real face. There is no paper, no screen and no edge to find. A model that looks only at the image has nothing to work with.

## Where it goes in

| Entry point | What happens | Mostly seen on |
|---|---|---|
| Virtual camera | Software pretends to be a camera | Desktop browsers, cloned Android apps |
| Emulator | The app runs on a virtual phone inside a computer | Android apps |
| Changed device | On a rooted or jailbroken phone, the camera functions are replaced | Mobile apps |
| Changed app | The app is modified and signed again | Mobile apps |
| Changed web page | A script or extension replaces the camera stream | Browsers |
| Capture hardware | A small box plays video as a real USB camera | Desktop |
| Direct API call | The attacker skips the app and uploads images | Any channel |

## What stops it

Work from top to bottom. The first three close the easy doors.

| Control | What it stops | Its limit |
|---|---|---|
| Decide on the server | Results that are changed in the app | Needs the image on the server |
| Bind each capture to one session | Old recordings of a request, uploads without a session | The attacker can open a session too |
| App and device attestation | Emulators, changed apps, many rooted phones | Mobile apps only. Verify the answer on your server. |
| Checks for virtual cameras, emulators and hooking | Common tools | Names and files can be changed, so treat it as a signal |
| Something unpredictable: coloured light, a random movement | Recordings | A live face swap can follow |
| Camera compared with motion sensors | Video that does not move with the phone | Needs app support and good tolerances |
| Links between sessions | Campaigns that reuse a background, device or face | Works after the first few cases |
| [Deepfake detection](deepfakes.md) | Generated or swapped faces | Not a genuine recording |

On Android, attestation means the Play Integrity API. On iOS, it means App Attest. The older SafetyNet service from Google has been switched off.

[Security hardening](../build/security.md) shows the session steps in detail.

## In a browser

A web page cannot prove which camera it uses. The camera name is only text that the attacker can change. If you offer the web:

- treat it as a higher-risk channel with stricter limits
- use coloured light or a random movement for everybody
- let the capture expire within a minute or two
- move risky sessions to your app, for example with a QR code

## Signs of a campaign

- Many people with the same room, light or posture in the background
- A camera name or resolution that does not fit the phone model
- A phone that reports no movement at all while the picture moves
- Frames that arrive at perfectly even intervals
- A sudden rise from one device model, app version or network
- The same image, or nearly the same, in two sessions

Group-IB counted 8,065 injection attempts against one financial institution in eight months. [Read the case](incidents.md#indonesia-2024-to-2025-virtual-cameras-at-scale).

## Ask for proof of testing

A normal PAD test does not cover injection. Ask your vendor or team for tests that follow [CEN/TS 18099](../standards/injection-testing.md), and add injection to your own [red team](../testing/red-team.md).

<div class="pb-next" markdown>
[Deepfakes](deepfakes.md)
[Harden the capture path](../build/security.md)
[Injection testing](../standards/injection-testing.md)
</div>
