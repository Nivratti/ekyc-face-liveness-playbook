# Common questions

## Can a face match replace liveness?

No. A photo of your customer matches your customer perfectly. [Each check stops another attacker](what-is-liveness.md#why-a-face-match-is-not-enough).

## Is passive liveness enough?

For many flows, yes, if it comes with injection checks and sensible limits. Without injection checks no method is enough, active or passive. See [methods](methods.md).

## Does a challenge stop deepfakes?

It stops recordings. It does not stop a live face swap, because the software follows the movements of the attacker. See [injection attacks](../attacks/injection.md).

## Does Face ID on the phone do the same job?

No. It shows that the person who enrolled on that phone is there. It cannot tell you that this person matches an ID document. It is useful later, for signing in.

## Does liveness work in a browser?

Yes, but a browser gives you little control over the camera and cannot prove that a real camera is used. Expect more injection attempts and more poor webcams. See [devices and browsers](../build/devices.md).

## Does an iBeta letter mean that a product is secure?

It means that one version resisted a defined set of attacks in a lab. It does not cover injection, other versions or your own setup. See [how to read a letter](../standards/lab-tests.md#how-to-read-a-letter).

## Which error rates should I expect?

There is no honest general number. Ask for the acceptance rate *per attack type* at a fixed refusal rate for genuine people, measured on phones like those of your customers. See [metrics](../testing/metrics.md).

## Why does the same person get different scores?

Light, blur, distance, pose and camera change every time. That is normal. Decide with bands and [allow a guided retry](../build/decisions.md).

## Is a low score always fraud?

No. Poor light and blur also lower the score. Check the image quality first, and never accuse a person because of one score.

## Do I need different thresholds?

Per channel or use case, often yes. Per age, gender or skin tone, no. Fix the model or the capture instead. See [fairness](../testing/fairness.md).

## Can twins pass?

A twin is a live person and looks like the other twin, so liveness passes and the face match may pass too. Use another factor for sensitive actions. See [people and process](../attacks/process.md).

## What about glasses, beards and head coverings?

Normal glasses, beards and head coverings that leave the face visible should work. Test it with real people. Sunglasses and face masks hide too much, so ask the person to take them off or offer another route.

## May we use customer selfies to train models?

Only with a legal basis for that purpose. Consent to an identity check does not cover training. See [privacy](../standards/privacy.md).

## What should a first version contain?

One use case, quality checks, a tested model, injection checks, three outcomes, a retry limit, a strong fallback, monitoring and a way back. The [go-live checklist](../operations/go-live.md) covers all of it.
