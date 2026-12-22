# Attack catalogue

A reference list of 55 attacks with short IDs for test plans, tickets and reports. Effort is a rough guide: low, moderate or high.

## P: in front of the camera

| ID | Attack | How it works | Effort | Main control |
|---|---|---|---|---|
| P1 | Office paper print | Photo on plain paper | Low | Liveness model |
| P2 | Photo print | Glossy or matte photo paper | Low | Liveness model |
| P3 | Large print | Life-size or poster | Low | Liveness model |
| P4 | Bent print | Paper curved like a head | Low | Liveness model |
| P5 | Cut-out print | Holes for eyes or mouth, or glass eyes glued on | Low | Liveness model |
| P6 | Photo on a screen | Still image on a phone or tablet | Low | Liveness model |
| P7 | Video on a phone or tablet | Recorded, with blinks and movement | Low | Liveness model |
| P8 | Video on a large screen | Sharp, frame out of view | Low | Liveness model |
| P9 | Shaped paper mask | Folded or layered paper on the face | Low | Liveness model |
| P10 | Latex or plastic mask | Bought in a shop | Moderate | Liveness model |
| P11 | Rigid 3D mask | Resin, plaster or 3D print | Moderate | Liveness model |
| P12 | Custom silicone mask | Flexible, painted, with hair | High | Liveness model |
| P13 | Mannequin or wax head | With a photo, make-up or wig | Moderate | Liveness model |
| P14 | Projection | A face projected on a white head | Moderate | Liveness model |
| P15 | Partial cover | Printed eyes or nose, printed glasses | Low | Liveness model on patches |
| P16 | Make-up, lenses or prosthetics | A live person changes their look | Moderate to high | Face match |
| P17 | Sleeping person | The phone is held in front of them | Low | Open eyes, a challenge |

## I: past the camera

| ID | Attack | How it works | Effort | Main control |
|---|---|---|---|---|
| I1 | Virtual camera on a computer | Software plays video as a webcam | Low | Injection checks |
| I2 | Virtual camera on a phone | A cloned app or changed system plays video | Moderate | Attestation |
| I3 | Emulator | The app runs on a virtual phone | Low | Attestation |
| I4 | Hooked camera functions | Changed on a rooted or jailbroken phone | Moderate | Attestation, hooking checks |
| I5 | Repackaged app | Checks removed, signed again | Moderate | Attestation |
| I6 | Replaced browser stream | Script or extension swaps the video | Low | Random light, strict limits |
| I7 | Capture hardware | A box plays video as a USB camera | Moderate | Random light, session links |
| I8 | Direct upload | Images sent to the API without the app | Low | Session binding |
| I9 | Repeated request | An earlier valid request is sent again | Low | One-time session |
| I10 | Changed traffic | Data altered between app and server | Moderate | TLS, signed payload |
| I11 | Changed result | The app is made to report "pass" | Moderate | Decide on the server |
| I12 | Relay | A genuine person does the check somewhere else, for the attacker's session | Moderate | Attestation, clear purpose |
| I13 | Different image for each check | Liveness sees one picture, face match another | Moderate | One image for all checks |

## D: what the fake shows

| ID | Content | How it works | Effort | Main control |
|---|---|---|---|---|
| D1 | Recorded genuine video | From an earlier session or a video call | Low | One-time session, random light |
| D2 | Animated photo | A still photo is moved by software | Low | Injection checks, liveness model |
| D3 | Recorded face swap | Prepared in advance | Moderate | Injection checks, deepfake detection |
| D4 | Live face swap | Follows the attacker in real time | Moderate | Injection checks, deepfake detection |
| D5 | Lip sync with cloned voice | Speaks any text on request | Moderate | Injection checks |
| D6 | Generated face | A person who does not exist | Low | Injection checks, issuer data |
| D7 | 3D avatar | A full head model from many images | High | Injection checks |
| D8 | Blended ID photo (morph) | One photo matches two people | Moderate | ID photo at its source |
| D9 | Edited image | Age, skin or quality changed | Low | Deepfake detection |

## H: people and process

| ID | Attack | How it works | Effort | Main control |
|---|---|---|---|---|
| H1 | Tricked customer | Believes the request is genuine | Low | Clear purpose, second channel |
| H2 | Forced customer | Acts under threat | Moderate | Limits, delays |
| H3 | Money mule | Opens an account for others | Low | Transaction monitoring |
| H4 | Twin or lookalike | Looks like the customer | Low | Second factor |
| H5 | Insider or bribed reviewer | Overrides or approves on purpose | Moderate | Two people, logs |
| H6 | Weak fallback | Fails on purpose to get an easier route | Low | Same strength everywhere |
| H7 | Session handed over | Another person continues | Low | Short, bound sessions |
| H8 | Flooded review | Many cases hide a few bad ones | Low | Limits, sorting |
| H9 | Coached applicant | Someone tells the person what to say | Low | Random questions, trained agents |

## M: the model

| ID | Attack | How it works | Effort | Main control |
|---|---|---|---|---|
| M1 | Score probing | Many tries, keep what helps | Moderate | Hide scores, limits |
| M2 | Crafted noise with the real model | Uses a stolen model file | High | Server decision, injection checks |
| M3 | Crafted noise with a copy | Uses a similar model | High | Different models together |
| M4 | Printed pattern | Glasses, patch or make-up pattern | High | Different models together |
| M5 | Copied model | Trained on your answers | High | Limits, alarms |
| M6 | Stolen model file | Taken from the app | Moderate | Server decision |
| M7 | Poisoned data | Wrong labels in training data | High | Label review, tracked sources |

[Attack map](attack-map.md) shows which control covers which group.

??? note "IDs of the first edition"

    Older test plans may use the first numbering. IDs that are not listed here are new.

    | ID now | ID before |
    |---|---|
    | P1 | A1.1 |
    | P2 | A1.2 |
    | P3 | A1.3 |
    | P4 | A1.9 |
    | P5 | A2.2, A3.1 |
    | P6 | A1.4, A1.5 |
    | P7 | A1.5, A1.7, A1.8 |
    | P8 | A1.6 |
    | P9 | A2.1 |
    | P10 | A2.7 |
    | P11 | A2.5, A2.6 |
    | P12 | A2.8, A2.9 |
    | P13 | A2.3, A2.4 |
    | P14 | A2.10 |
    | P15 | A1.10, A3.2 |
    | P16 | A3.3 to A3.5 |
    | I1 | B1.1, B3.4 |
    | I3 | B1.4 |
    | I4 | B1.2, B1.3, B1.5 |
    | I5 | B3.1 |
    | I6 | B3.3 |
    | I9 | B2.1 |
    | I10 | B2.2 |
    | I11 | B2.3, B3.2 |
    | I12 | B3.5 |
    | I13 | D2.2 |
    | D2 | C1.3, C1.5 |
    | D3 | C1.1 |
    | D4 | C1.2 |
    | D5 | C1.4, C1.6 |
    | D6 | C2.1 to C2.3 |
    | D7 | C4.3, C4.4 |
    | D8 | C3.1 |
    | D9 | C3.2, C4.1, C4.2 |
    | H2 | D1.1 |
    | H3 | D3.3 |
    | H4 | D3.1, D3.2 |
    | H5 | D1.2, D1.3 |
    | H6 | D2.3 |
    | H7 | D2.1 |
    | M1 | E2.1, E2.3 |
    | M2 | E1.1 |
    | M3 | E2.2, E3.2 |
    | M4 | E1.2, E1.3 |
    | M5 | E3.1, E3.2 |
