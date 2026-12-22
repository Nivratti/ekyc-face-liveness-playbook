# People and process

In these attacks a real person is in front of the camera. Liveness passes, and it is right to pass. Only your process can help.

| What happens | What helps |
|---|---|
| **The customer is tricked.** A caller says "confirm your account" and the victim takes the selfie. | Show in the app what the selfie will approve. Confirm risky steps on a second channel. Add a delay for new payees. |
| **The customer is forced.** Someone stands next to them. | Limits and delays, a quiet way to ask for help, trained staff. |
| **A money mule** opens an account with their own ID, for someone else. | Watch the transactions and the links between accounts. |
| **A twin or lookalike** takes the place of the customer. | A second factor for sensitive actions. Never rely on the face alone. |
| **The session changes hands** after the selfie. | Short sessions on one device. Tie the approval to one action. |
| **An employee** overrides a refusal. | Two people for every override, complete logs, random re-checks. |
| **The attacker fails on purpose** to reach an easier manual route. | A fallback of the same strength. |
| **Reviewers are flooded** with cases. | Limits per device, automatic sorting, an alarm on the queue length. |
| **Face videos are collected** in fake job interviews or apps, for later use. | [Injection checks](injection.md), and customer education. |

## Design the fallback first

Attackers look for the easiest way in, and that is often the route for people who failed.

- Give the fallback the same evidence level as the main route.
- Count how many approvals come through it, and compare the fraud rates.
- Send people there for a reason that is recorded.
- Limit how often one device, ID or face can use it.

## Help your reviewers

- Show them the image, the document and the reasons, not only a score.
- Train them with real attack examples, and repeat the training.
- Mix known test cases into the queue to measure how well they decide.
- Do not reward speed alone.

People are weak at spotting good masks and deepfakes. A human review adds judgement about the whole case. It does not replace the technical checks.

## Tell customers three things

1. We never ask for a selfie during a phone call that you did not start.
2. The app always says what your selfie will confirm.
3. If someone pressures you, stop and call the number on your card.

<div class="pb-next" markdown>
[Decisions and retries](../build/decisions.md)
[Incident response](../operations/incident-response.md)
</div>
