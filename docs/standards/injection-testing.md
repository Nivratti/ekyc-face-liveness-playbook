# Injection testing

A PAD test checks what is shown *to* the camera. An injection test checks whether fake data can get *past* it. You need both.

<p class="pb-checked">Checked in December 2026</p>

| | PAD test | Injection test |
|---|---|---|
| The attacker | Holds something in front of the camera | Replaces the camera image with software or hardware |
| What is tested | Camera, quality checks, liveness model | App, browser, device checks, data path, server |
| Document | ISO/IEC 30107-3 | CEN/TS 18099 |
| Typical evidence | Letter from a lab such as iBeta | Report from a lab with experience in this field |
| Repeat after | A new model, camera library or limit | A new app version, SDK, browser or system version |

A perfect PAD result says nothing about injection. The best attack on the camera path is a clean recording of a real face.

## The documents

**CEN/TS 18099** is a European technical specification for detecting injected biometric data. It was [published in November 2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) and has a [2026 edition](https://www.sis.se/en/produkter/information-technology-office-machines/it-security/sis-cents-180992026/). Ask which edition a report uses.

**ISO/IEC 25456** will be the international standard. It is [still a draft](https://www.iso.org/standard/90473.html), so nobody can be tested "according to ISO/IEC 25456" in a final sense.

**NIST SP 800-63A-4**, section 3.14, is not a test method but a list of [duties for identity services](nist.md#injection-and-forged-media): detect virtual cameras, emulators and jailbroken devices, and check all media for manipulation.

## What to ask a vendor

- [ ] Which edition of which document did the lab use?
- [ ] Which platforms were tested: Android, iOS, mobile browser, desktop browser?
- [ ] Which [entry points](../attacks/injection.md#where-it-goes-in) were tried?
- [ ] Which content was injected: recordings, animated photos, live face swaps?
- [ ] Was the complete product tested, including server and session checks?
- [ ] How many attempts were made, and how many passed?
- [ ] Were genuine users refused by the same checks, for example people with unusual phones?
- [ ] Which app and SDK version does the report name?

"We detect injection" without these answers is a claim, not evidence.

## Test it yourself

Use your own test accounts and your own app. Give each row to your [red team](../testing/red-team.md):

| Goal | A good result |
|---|---|
| Use a virtual camera in the desktop browser | Refused or sent to a stricter route, with an alert |
| Run the app in an emulator | Attestation fails, no liveness result is accepted |
| Use a changed copy of the app | Attestation fails |
| Send an image directly to the API | Refused, because no valid session exists |
| Send yesterday's capture again | Refused, because its session is closed |
| Swap the image after capture | Refused, because the signature does not match |
| Use an old app version | Refused, or limited to low-risk actions |

Record *which* control reacted. If only the liveness model stopped the attack, the next version of the fake may pass.

## How often

- With every release that changes the app, the SDK or the session logic
- When Android, iOS or a large browser gets a new main version
- When fraud teams or news report a new tool
- At least once a year by an external team

<div class="pb-next" markdown>
[Injection attacks](../attacks/injection.md)
[Security hardening](../build/security.md)
[NIST](nist.md)
</div>
