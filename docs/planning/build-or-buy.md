# Build or buy

Training a first model takes weeks. Keeping it good against new attacks takes a team, every year. That second part should decide.

<div class="pb-outcomes" markdown>
<div class="pb-outcome pb-outcome--ok" markdown><div class="pb-outcome__title">Buy</div><span class="pb-outcome__meta">A tested product</span><p markdown="span">You start quickly and depend on the vendor for new attacks, prices and changes.</p></div>
<div class="pb-outcome pb-outcome--info" markdown><div class="pb-outcome__title">Combine</div><span class="pb-outcome__meta">Bought check, own rules</span><p markdown="span">The vendor detects. You own sessions, policy, fraud signals, monitoring and the data.</p></div>
<div class="pb-outcome pb-outcome--warn" markdown><div class="pb-outcome__title">Build</div><span class="pb-outcome__meta">Own models</span><p markdown="span">Full control over data and model. You also own every attack that passes.</p></div>
</div>

Most teams are best served by the middle way. The parts that make your system *yours* are the policy and the links between sessions, not the network that looks at pixels.

## What building really includes

- [ ] Attack data that is new every quarter: prints, screens, masks, injected video
- [ ] Genuine data from many people and phones, with consent for training
- [ ] A team for models, capture apps, security and operation
- [ ] Capture software for Android, iOS and the web, kept up to date
- [ ] Injection and device checks
- [ ] Independent lab tests, again after changes
- [ ] Monitoring and people who react at night

If one line has no owner, you are not ready to build.

## Compare on the same points

| Point | Buy | Combine | Build |
|---|---|---|---|
| Time until the first pilot | Shortest | Short | Longest |
| New attacks | The vendor reacts | The vendor reacts, you add rules | You react |
| Control over limits | Depends on the product | Yes | Yes |
| Where images go | To the vendor, or on your servers if offered | Your choice in the contract | Your servers |
| Proof from a lab | Vendor's letter, for its version | Vendor's letter plus your tests | You order it |
| Costs | Per check | Per check plus a small team | A team, whatever the volume |
| Changing your mind | New integration | Swap one part | Hard, because the knowledge sits in your team |

## Questions that decide

1. **Is face checking your product, or one step in it?** Only the first is a strong reason to build.
2. **May images leave your servers?** If not, look for a product that you can run yourself.
3. **How many checks per year?** Price per check is fine for small numbers. A fixed team pays off only for very large ones.
4. **Who reacts on Saturday when a new attack appears?** Name the person.
5. **Can you change the vendor in three months?** If not, plan a thin layer of your own in between.

## Keep the way out open

Whatever you choose, put your own service between the app and the check:

<div class="pb-layers" markdown>
<div class="pb-layer" markdown>
<span class="pb-layer__name">App</span>

- Your screens
- Your session

</div>
<div class="pb-layer pb-layer--accent" markdown>
<span class="pb-layer__name">Your service</span>

- One API of your own
- Policy and limits
- Records and versions

</div>
<div class="pb-layer" markdown>
<span class="pb-layer__name">Liveness check</span>

- Vendor A today
- Vendor B or your own model tomorrow

</div>
</div>

With this layer you can compare two products on the same sessions, and replace one without a new app.

## Open source and pre-trained models

They are good for learning, prototypes and as a second opinion. Before you use one for real customers, check the licence of the code, of the weights *and* of the training data. Then test it like any other product. Public models are also known to attackers, who can study them at home.

<div class="pb-next" markdown>
[Choose a vendor](vendors.md)
[Business case](business-case.md)
[Architecture](../build/architecture.md)
</div>
