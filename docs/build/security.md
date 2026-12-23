# Security hardening

The model judges the image. These controls make sure that the image, the session and the answer are real.

## Controls by layer

| Layer | Control | When |
|---|---|---|
| Session | Created by the server, valid once, expires in minutes | First release |
| Limits | Per session, phone, account, ID number and network | First release |
| API | Keys only on the backend, TLS, checked size and format | First release |
| App and device | Play Integrity or App Attest, checked on your server | First release |
| Stored data | Encrypted, short retention, access logged | First release |
| Capture | Signals for virtual cameras, emulators and hooking. Random light. | Next |
| Payload | Capture signed and encrypted in the app, with the one-time value | Next |
| Connection | Certificate pinning with backup pins and a plan to change them | Next |
| App code | Obfuscation, checks for changes and debuggers | Next |
| Model file | Encrypted in the app. Expect that it will leak one day. | Later |

## Bind the capture to the session

<div class="pb-seq">
<div class="pb-seq__lanes"><span>App</span><span>Your backend</span><span>Platform service</span></div>
<ol class="pb-seq__msgs">
<li class="ab">Start</li>
<li class="ba">Session ID and one-time value</li>
<li class="a">Get an attestation for this value</li>
<li class="a">Capture, then sign image, value and time</li>
<li class="ab">Signed capture and attestation</li>
<li class="bc">Is this attestation genuine?</li>
<li class="cb">Verdict for app and device</li>
<li class="b">Value unused and not expired? Signature correct?</li>
<li class="b">Only now run liveness</li>
<li class="ba">Pass, retry or refer</li>
</ol>
</div>

The platform service is Google Play for the Play Integrity API. For App Attest, your server checks the certificate chain from Apple itself, so steps 6 and 7 happen on your side.

| This step | Stops |
|---|---|
| One-time value | A capture that was recorded earlier |
| Short lifetime | Time to prepare a matching video |
| Attestation | Emulators, changed apps, many rooted phones |
| Signature | Images that are exchanged on the way |
| Decision on the server | An app that was changed to say "pass" |

## Helpful, but not enough alone

- **Root and jailbreak detection.** Tools exist to hide both.
- **Names of virtual cameras.** The attacker can rename them.
- **Certificate pinning.** The owner of a phone can remove it.
- **Obfuscation.** It costs the attacker time. It does not stop them.
- **A challenge.** It stops recordings and not live face swaps.

Use each one as a signal. Let several weak signals together lead to a stricter route.

## Limits that work

| Limit | Example | Why |
|---|---|---|
| Per session | 2 liveness attempts | No probing |
| Per phone and day | 6 sessions | One phone rarely serves many people |
| Per ID number and day | 3 sessions | Stolen IDs are tried again and again |
| Per network and hour | From your own traffic | Offices and mobile networks share addresses |

Shared phones are normal in some families and shops. Start with an alert, look at real traffic, then block.

## Check yourself

- [ ] A capture cannot be used in two sessions
- [ ] The backend refuses a session that it did not create
- [ ] An attestation that is missing or fails leads to a stricter route
- [ ] The app never receives a score
- [ ] API keys are not in the app
- [ ] An error in any security check never ends in a pass
- [ ] Security signals are stored with the case
- [ ] Somebody receives an alert when signals rise
- [ ] A [red team](../testing/red-team.md) has tried to break all of the above

<div class="pb-next" markdown>
[Injection attacks](../attacks/injection.md)
[Red team](../testing/red-team.md)
[Privacy](../standards/privacy.md)
</div>
