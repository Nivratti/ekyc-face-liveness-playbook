# Choose a vendor

Demos always work. Compare evidence, then test the best two products yourself, on your phones and with your attacks.

<ol class="pb-flow pb-flow--numbered" markdown>
<li markdown="span"><strong>Needs</strong>Use case, channels, attacks, countries</li>
<li markdown="span"><strong>Questions</strong>Short list, written answers</li>
<li class="pb-flow__accent" markdown="span"><strong>Own test</strong>Two products, same attacks, same people</li>
<li markdown="span"><strong>Contract</strong>What was promised becomes a clause</li>
<li markdown="span"><strong>Pilot</strong>Small, real, with a way back</li>
</ol>

## Must-haves

If one of these is missing, stop here:

- [ ] Error rates for each attack type *and* the refusal rate of genuine people at the same threshold
- [ ] A lab letter for the version you will get, with a [clear scope](../standards/lab-tests.md#how-to-read-a-letter)
- [ ] An answer to [injection](../standards/injection-testing.md#what-to-ask-a-vendor), with test evidence
- [ ] A written statement on where images go, how long they stay and that nobody trains on them without your consent
- [ ] Notice before a new model goes live

## Questions to send

=== "Attacks"

    1. Which attack types did you test, with how many attempts, people and phones?
    2. What is the *highest* acceptance rate among them?
    3. How do you detect virtual cameras, emulators and changed apps?
    4. Which deepfake tools were in your last test, and when was it?
    5. How fast did you react to the last new attack? Give the dates.

=== "Genuine people"

    1. How many genuine people are refused at the threshold you recommend?
    2. What are the results by age, gender and skin tone? How many people were in each group?
    3. Which phones, cameras and browsers are supported, and which work poorly?
    4. How does it work for people who cannot see, hear, speak or move their head?

=== "Technology"

    1. What runs on the phone and what on the server?
    2. Can we run it on our own servers or in our region?
    3. How large is the SDK, and which permissions does it need?
    4. How long does a check take, at the 95th percentile, from our country?
    5. Do we get scores, reasons and versions, or only yes and no?
    6. Can we set the limits ourselves?

=== "Data"

    1. Which data do you store, where and for how long?
    2. Which other companies receive it?
    3. Do you use customer images for training? How can we say no?
    4. How do you delete one person on request, and how fast?

=== "Service"

    1. How do you announce new versions, and can we delay them?
    2. What happens when your service is down?
    3. Whom do we call at night about an attack?
    4. What does it cost, including retries and failed attempts?
    5. Can we speak to two customers of our size?

## Score the answers

Agree on the weights before you see the offers.

| Area | Example weight | What earns full points |
|---|---|---|
| Attacks in front of the camera | 25 | Low rates per type, large numbers, recent tests |
| Injection and deepfakes | 25 | Tested on all your channels, by a third party |
| Genuine people and fairness | 20 | Few refusals, groups reported, accessible route |
| Integration and control | 10 | Scores, reasons, versions, own limits |
| Privacy | 10 | Your region, short storage, no training |
| Operation and price | 10 | Fast reaction, clear price |

## Test two products yourself

1. Use your own app frame and 20 or more phones from [your traffic](../build/devices.md#choose-the-test-phones-from-your-own-traffic).
2. Record the *same* genuine people and the *same* attacks for both.
3. Ask each vendor to set its threshold for 2% refused genuine people. Then compare the attacks that pass.
4. Include a web test with a virtual camera.
5. Do not tell the vendor which attacks you use.
6. Let the vendor explain every accepted attack. The quality of the explanation tells you a lot.

Two weeks are usually enough. [How many attacks you need](../testing/test-plan.md#how-many-attacks-are-enough) depends on the difference you want to see.

## Warning signs

| You hear | Ask |
|---|---|
| "99.9% accurate" | For which attack, at which refusal rate, on how many attempts? |
| "ISO certified" | May we see the letter and the version? |
| "Our AI detects all deepfakes" | Which tools, and does it work for injected video? |
| "The threshold is a trade secret" | How can we control our own risk then? |
| "We never had a successful attack" | How would you know? |

## Clauses for the contract

- [ ] Limits for attacks and refusals, with the test method that measures them
- [ ] Notice of new versions, for example 30 days, and the right to stay on the old one for a while
- [ ] Reaction times for a new attack: first answer, first protection, final fix
- [ ] Availability, speed and what counts as a failure
- [ ] Data location, storage time, other companies, no training without consent
- [ ] Your right to test and attack the product, and to use an external lab
- [ ] A new lab test at agreed intervals and after large changes
- [ ] Who pays when an attack passes that the vendor had promised to stop
- [ ] Help and data export when the contract ends

This is a checklist for the talk with your lawyers, not legal advice.

<div class="pb-next" markdown>
[Build or buy](build-or-buy.md)
[Read a lab letter](../standards/lab-tests.md#how-to-read-a-letter)
[Go-live checklist](../operations/go-live.md)
</div>
