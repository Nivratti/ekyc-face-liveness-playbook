# Key terms

Short definitions of the words used in this playbook.

## Liveness

| Term | Meaning |
|---|---|
| Liveness detection | Checking that a real person is in front of the camera |
| Presentation attack (PA) | Showing something to the camera to fool the system |
| Presentation attack detection (PAD) | The standard term for detecting such attacks |
| Presentation attack instrument (PAI) | The object used, such as a printed photo or a mask |
| PAI species | One kind of instrument, such as "matte print" or "silicone mask" |
| Bona fide presentation | A genuine person using the system normally |
| Injection attack | Sending fake images past the camera into the app or the API |
| Challenge | A request to the person, such as "turn left" |
| Passive, active, hybrid | Without a request, with a request, or a mix. See [methods](methods.md). |

## Error rates

| Term | Meaning |
|---|---|
| APCER | Share of attacks of *one* type that are accepted as genuine. Report the worst type. |
| BPCER | Share of genuine people who are refused as an attack |
| IAPAR | Share of impostor attacks that pass the *whole* system: liveness and face match together |
| Non-response rate | Share of attempts without an answer (APNRR for attacks, BPNRR for genuine people) |
| ACER | Average of APCER and BPCER. Common in papers, not part of ISO/IEC 30107-3, and it hides the worst case. |
| EER | The error rate at the threshold where both errors are equal |
| FMR and FNMR | Errors of the *face match*: a wrong person matches, or the right person does not |
| Operating point | The threshold you use, with the error rates that belong to it |
| DET curve | Both error rates for every threshold, in one curve |

APCER and FMR are different things. FMR counts other people who look alike. APCER counts attacks.

## Attacks

| Term | Meaning |
|---|---|
| Replay | Showing a photo or video on a screen |
| Face swap | Software puts another face on a person, also live |
| Reenactment | Software moves a still photo of a face |
| Morph | One image blended from two people that matches both |
| Synthetic identity | An invented person, often with a generated face and real data mixed in |
| Virtual camera | Software that looks like a camera and plays a video |
| Hooking | Changing how an app works while it runs |
| Rooted or jailbroken | A phone on which the user has removed the protections of the system |

## Models and signals

| Term | Meaning |
|---|---|
| Score | The output of the model. Here 0 to 100, and higher means more likely live. |
| Threshold | The score where the decision changes |
| Calibration | Adjusting scores so that a value means the same everywhere |
| Fusion | Combining several scores or signals into one decision |
| Domain shift | New phones, light or attacks that differ from the training data |
| Moiré | A pattern that appears when a camera photographs a screen |
| Halftone | The small dots of a print |
| rPPG | Reading the pulse from small colour changes in video |

## Security

| Term | Meaning |
|---|---|
| Session binding | Tying a capture to one session, so that it cannot be used again |
| Nonce | A random value that is valid once |
| Attestation | Google or Apple confirms that the app and the device are genuine |
| Rate limit | A maximum number of attempts in a period |

## eKYC and rules

| Term | Meaning |
|---|---|
| KYC, eKYC | Know your customer: checking who a customer is, here online |
| CDD, EDD | Customer due diligence, and the stricter version for higher risk |
| V-CIP | India's video-based customer identification process |
| PEP | Politically exposed person, who needs closer checks |
| DPIA | Data protection impact assessment |
| FRTE, FATE | NIST's face recognition and face analysis tests, called FRVT until 2023 |

<div class="pb-next" markdown>
[Common questions](faq.md)
[Metrics in detail](../testing/metrics.md)
</div>
