# NIST

NIST writes rules for identity services of the US government and tests algorithms. Both are useful outside the United States, because they are free, precise and widely quoted.

<p class="pb-checked">Checked in December 2026</p>

## Onboarding: SP 800-63A-4

The current version, final since 2025. If an identity service collects a face from a distance, it has to meet these points:

| Topic | Requirement |
|---|---|
| Liveness | PAD is mandatory |
| Attacks | Less than 7% of impostor attacks may pass the complete system (IAPAR) |
| Test method | ISO/IEC 30107-3:2023 |
| Face match | At most 1 false match in 10,000, at most 1 false non-match in 100 |
| Groups of people | No group more than 25% worse than the overall result |
| Threshold | One fixed threshold for everybody |
| Tests | Regularly by an independent body, with published results |
| Duplicate search | No automatic refusal. A person has to confirm the match, because twins exist. |

Source: [NIST SP 800-63A-4](https://pages.nist.gov/800-63-4/sp800-63a.html).

!!! note "7% is a floor, not a target"
    It covers the complete system and was written for many kinds of services. For a bank it is a minimum. Set [your own limit](../planning/business-case.md).

## Injection and forged media

New in this version (section 3.14). It applies to every remote process, with or without an agent.

| Must | Should |
|---|---|
| Use controls that show that a real sensor made the image, such as detection of virtual cameras, emulators and jailbroken devices | Use device attestation or authenticate the sensor |
| Check all media for signs of manipulation | Look for traces of known deepfake tools |
| Test this analysis with forged and genuine media, and document the error rates | Add manual review for detection errors |
| Use protected and authenticated connections | Detect forged media without extra steps for the person |
| In video calls: train agents, and ask for random movements | |

## Sign-in: SP 800-63B-4

A face is not a password. For signing in, [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) says:

- A face may only be used together with a physical device that belongs to the person.
- PAD is mandatory for faces.
- The complete system should let less than 7% of attacks pass.
- After five failed attempts in a row, or ten with tested PAD, the system must slow down.
- There must always be a way to sign in without biometrics.

A selfie alone is therefore not enough to reset an account. Combine it with the known phone.

## The NIST algorithm tests

In 2023 NIST split its face test programme, known as FRVT, into two parts:

| Name | Tests |
|---|---|
| FRTE | Face recognition: who is it? |
| FATE | Face analysis: attack detection, quality, age, morphs |

The PAD report of September 2023 ([NIST IR 8491](https://pages.nist.gov/frvt/html/frvt_pad.html)) compared 82 algorithms from 45 developers on nine attack types. Three lessons are still useful:

- No algorithm was good at every attack type.
- Results for one attack type say little about another.
- [Combining algorithms](https://www.biometricupdate.com/202310/biometric-presentation-attack-detection-shows-maturity-in-nist-evaluation) gave better results than single ones. See [score fusion](../models/fusion.md).

The PAD test is closed, so a vendor cannot submit today. A result from 2023 describes an algorithm from 2023, tested on images and not in a real app.

## How to use this outside the US

- Copy the *structure* into your own requirements: method, metric, limit, groups, publication.
- Name the exact document and version, such as "SP 800-63A-4". The older version 3 had weaker rules.
- Do not write "NIST approved". NIST does not approve products.

<div class="pb-next" markdown>
[Regulations by region](regulations.md)
[Fairness](../testing/fairness.md)
[Injection testing](injection-testing.md)
</div>
