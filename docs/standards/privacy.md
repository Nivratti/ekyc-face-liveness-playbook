# Privacy

People can change a password. They cannot change their face. Collect as little as possible, keep it for a short time and explain it well.

## What you hold

| Data | How sensitive | Default |
|---|---|---|
| Video | Very high: face, voice, home | Do not send it if one photo is enough |
| Selfie | High | Delete when the decision is final, unless a rule says keep |
| Face template | High: can be used to search for a person | Encrypt, separate from the name, never reuse for another purpose |
| Liveness score and reasons | Medium | Keep with the decision |
| Device and network signals | Medium | Keep for fraud work, with a time limit |
| Logs | Must not contain any of the images above | Check them regularly |

## Is a liveness check biometric processing?

A liveness check alone does not identify anybody. In eKYC the same selfie goes to the face match a second later, and that does. Treat the whole flow as biometric processing. It is simpler and safer than arguing about each step.

## Six decisions before launch

<ol class="pb-gates" markdown>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Why?</strong>One purpose, in one sentence</div><div class="pb-exit pb-exit--warn" markdown="span">"To improve our service" is a second purpose</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>On which legal basis?</strong>Consent, a legal duty or another ground</div><div class="pb-exit pb-exit--info" markdown="span">In the EU, biometric data needs an extra exception</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>What is the alternative?</strong>For people who say no or cannot do it</div><div class="pb-exit pb-exit--warn" markdown="span">Without a real choice, consent is not free</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>How long?</strong>A number of days for each type of data</div><div class="pb-exit pb-exit--warn" markdown="span">"As long as necessary" is no answer</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>Where, and who else?</strong>Countries, vendors, their suppliers</div><div class="pb-exit pb-exit--info" markdown="span">Check [your local rules](regulations.md)</div></li>
<li markdown><div class="pb-gates__q" markdown="span"><strong>What can go wrong for the person?</strong>Write it into the impact assessment</div><div class="pb-exit pb-exit--ok" markdown="span">Reduce it before launch</div></li>
</ol>

## Set the retention time

Anti-money-laundering rules often ask you to keep proof of the identity check for years. That is a duty for *certain records*, and not for every image you ever took.

| Data | Example |
|---|---|
| Failed quality attempts | Delete at once |
| Selfie of an approved customer | As long as your KYC rule asks for it, locked away from daily use |
| Selfie of a person who gave up | A few days |
| Refused as a spoof | Some months for the fraud team, with a fixed end |
| Images for training | Only with a separate legal basis, until it is withdrawn |

The times are examples. Your lawyers set the real ones. Then let software delete the data, also in backups, in the review tool and at the vendor.

## Say it in plain words

Show this *before* the camera starts, not on page 14 of the terms:

> We take a photo to check that you are a real person and that you match your ID. **[Vendor]** processes it for us in **[country]**. We delete it after **[time]**. You can also **[visit a branch or call us]** instead. [Read more]

## Rights that your system must support

- [ ] Show a person what you hold about them
- [ ] Delete it, also at the vendor, unless a law says keep
- [ ] Withdraw consent as easily as it was given
- [ ] Ask for a human to look at a refusal. A score alone must not be the last word.
- [ ] Correct a wrong match or a wrong fraud mark

## Protect it

- [ ] Encrypted on the way and in storage, with keys that you control
- [ ] Images, names and scores in separate places
- [ ] Access for named people only, for a reason, with a log
- [ ] No images in e-mails, tickets, chat or test systems
- [ ] Test data from people who agreed, never from real customers
- [ ] The vendor may not train on your images unless you agreed in writing

## Useful articles of the GDPR

| Article | Topic |
|---|---|
| 9 | Biometric data and the exceptions |
| 13 | What to tell people |
| 17 | Deletion |
| 22 | Automated decisions |
| 28 | Contracts with vendors |
| 33, 34 | Data breaches |
| 35 | Impact assessment |

Full text: [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj). Other countries follow similar ideas with other words and deadlines.

<div class="pb-next" markdown>
[Regulations by region](regulations.md)
[Vendor contracts](../planning/vendors.md)
[Data for training](../models/data.md#permission)
</div>
