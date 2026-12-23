# Use cases

The same check needs different settings when somebody opens an account, sends money or has lost a phone. Start with the damage that a passed attack can do.

<div class="pb-grid-table pb-grid-table--dense" markdown>

| Use case | Compare the face with | Method to start with | A second factor? | If unsure |
|---|---|---|---|---|
| [Open an account](#open-an-account) | ID photo | Hybrid | Phone number, document chip | Review |
| [Video KYC](#video-kyc-with-an-agent) | ID photo | Passive in the background, agent asks | The agent | Agent decides |
| [Approve a transfer](#approve-a-large-transfer) | Enrolled face | Challenge | Known phone | Hold the money |
| [Recover an account](#recover-an-account) | Enrolled face and ID | Challenge, strictest limits | Known phone, waiting time | Branch or video call |
| [Pay out a loan](#pay-out-a-loan) | ID photo or enrolled face | Hybrid | Account in the same name | Review |
| [Kiosk or agent](#kiosk-or-field-agent) | ID photo | Near-infrared or passive | Agent or card | Staff |

</div>

## Open an account

The most common case. You have never seen this person, so the ID document is your only reference.

- **Main risks:** injected video with stolen or invented identities, blended ID photos, mules
- **Do:** check the document and the selfie in one session, search for the same face under other names, look at the first payments
- **Avoid:** a flow that approves people when a check does not answer

## Video KYC with an agent

A trained person speaks with the customer. Liveness runs silently next to the call.

- **Main risks:** live face swap, coached or forced customers, tired agents
- **Do:** ask for something unexpected, such as a hand in front of the face, show the agent clear signals, record what the rule asks for
- **Avoid:** agents who trust a green light. The signal helps, the agent decides.
- **India:** V-CIP has [its own list of duties](../standards/regulations.md)

## Approve a large transfer

You already know this customer and have an enrolled face.

- **Main risks:** a taken-over phone, a customer who was tricked by a caller
- **Do:** show the amount and the payee next to the camera picture, tie the selfie to this one transfer, wait before the first payment to a new payee
- **Avoid:** using it for every small payment. People get used to it and stop reading.

A live face proves presence. It does not prove that the customer understands what is happening. See [people and process](../attacks/process.md).

## Recover an account

The most attractive target: one success gives the whole account.

- **Main risks:** a photo or video of the customer from social media, answers that were stolen earlier
- **Do:** use the strictest limits, combine face and known phone, tell the customer on every known channel, limit payments for the first days
- **Avoid:** changing phone number, e-mail and limits in the same session

## Pay out a loan

Money leaves at once, so a mistake cannot be corrected later.

- **Main risks:** stolen identity, an applicant who acts for somebody else
- **Do:** repeat liveness just before the payment, pay only to an account in the same name
- **Avoid:** using the selfie from an application that is weeks old

## Kiosk or field agent

You choose the camera and the light, and somebody is close by.

- **Main risks:** masks, tampered devices, agents who are paid per customer
- **Do:** use near-infrared, watch for tampering, compare the results of each agent
- **Avoid:** letting an agent take the photo of a photo when the network is slow

## Customers from other countries

- Expect many document types. Not every document has a readable photo or a chip.
- Accept other alphabets, name orders and head coverings.
- Check where the data may be [stored and processed](../standards/regulations.md).
- Test on the phones that people use *there*.

## Settings in one place

| Setting | Lower risk | Higher risk |
|---|---|---|
| Bands | Wide pass band | Narrow pass band, wide middle |
| Challenge | Only when unsure | For everybody |
| Liveness attempts | 3 | 2 |
| Session lifetime | 10 minutes | 3 minutes |
| Injection signals | Raise the risk | Stop the session |
| Review | Sample | Every unclear case |

The numbers are a start. [Your own costs](business-case.md) decide.

<div class="pb-next" markdown>
[Decisions and retries](../build/decisions.md)
[Business case](business-case.md)
[Build or buy](build-or-buy.md)
</div>
