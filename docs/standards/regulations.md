# Regulations by region

What public rules say about face checks from a distance. A short map for product teams, not legal advice.

<p class="pb-checked">Checked in December 2026. Rules change, so open the source before you decide.</p>

<div class="pb-grid-table pb-grid-table--dense" markdown>

| | Liveness named? | Injection or deepfakes named? | Where data may be stored |
|---|---|---|---|
| [India](#india), bank video KYC | Yes, required { .pb-c-ok } | Not by name. Forged cases must be reported. { .pb-c-warn } | Recordings in India |
| [EU](#european-union), financial onboarding | Yes, for flows without an agent { .pb-c-ok } | Not by name. Fraud tests before use. { .pb-c-warn } | GDPR rules for transfers |
| [US](#united-states), federal services | Yes, required { .pb-c-ok } | Yes, required { .pb-c-ok } | Depends on the agency |
| [Singapore](#singapore), finance | Good practice { .pb-c-warn } | Yes, good practice { .pb-c-warn } | Local data protection law |
| [Hong Kong](#hong-kong), banks | Good practice { .pb-c-warn } | Yes, good practice { .pb-c-warn } | Local data protection law |

</div>

## India

**RBI KYC Directions 2025.** In November 2025 the Reserve Bank of India reissued its KYC rules as separate texts for each type of institution. The points below come from the [text for small finance banks](https://rbi.org.in/scriptS/BS_ViewMasDirections.aspx?id=13109), paragraph 27. Read the one for your licence.

For the video-based process (V-CIP) the bank must have:

- end-to-end encryption
- a block for connections from IP addresses outside India or with a false origin
- location and time stamps in the recording
- face liveness or spoof detection, and a face match
- security tests and audits
- trained bank staff who run the call
- recordings stored in India

The bank also has to learn from forged and nearly successful cases, and report detected forgeries as a cyber event.

**Accessibility.** In April 2025 the Supreme Court of India (*Pragya Prasun v. Union of India*, 2025 INSC 599) asked for digital KYC that people with disabilities can use. A blink must not be the only way to pass liveness.

**Data protection.** The [DPDP Rules 2025](https://www.barandbench.com/law-firms/view-point/meity-notifies-final-digital-personal-data-protection-rules-2025) were notified in November 2025. The main duties apply from May 2027. The law has no special category for biometric data, and transfers abroad are allowed unless the government restricts them. RBI's storage rule for V-CIP is stricter.

## European Union

**EBA guidelines on remote onboarding** ([EBA/GL/2022/15](https://prod.finanssivalvonta.fi/contentassets/8c34ef1c85d44d0b9c9cb6d18aaad682/2022_15_en_final-report.pdf)), in use since October 2023:

- Without an agent (paragraph 41): good image quality, a picture taken at the time of the check, liveness detection, active or passive, and a strong algorithm for the face match
- With an agent (42 and 43): trained staff, an interview guide and unexpected requests
- For all: test before use, including impersonation fraud, then monitor and correct (18 to 22)

**New anti-money-laundering regulation.** [Regulation (EU) 2024/1624](https://eur-lex.europa.eu/eli/reg/2024/1624/oj) applies directly in all member states from 10 July 2027.

**GDPR.** A face check that identifies a person is processing of biometric data (Article 9). It needs a legal basis *and* an exception such as explicit consent. See [privacy](privacy.md).

**AI Act.** Systems that only confirm that a person is who they claim to be are not on the list of high-risk biometric systems. Other parts of your flow can be, such as credit scoring. After the [2026 changes](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai), the duties for high-risk systems on this list start on 2 December 2027.

## United States

**Federal identity services** follow [NIST SP 800-63-4](nist.md). PAD and controls against injection are mandatory there. Many private companies use it as a guide.

**Banks** have no general rule that names liveness. In November 2024 the financial crime authority FinCEN warned banks about deepfake media in identity checks (alert FIN-2024-Alert004) and listed warning signs.

**State laws on biometric data** differ. The strictest one is the Illinois Biometric Information Privacy Act (BIPA): a public retention policy, a written release *before* you collect a face scan, deletion at the latest three years after the last contact, and people can sue. Some financial institutions are exempt. Ask a lawyer for each state.

## Singapore

**MAS paper on deepfakes.** In September 2025 the Monetary Authority of Singapore published [Cyber Risks Associated with Deepfakes](https://www.mas.gov.sg/regulation/circulars/cyber-risks-associated-with-deepfakes). It is information and good practice, not a new rule. It describes three risks: biometric checks that are defeated, people who are deceived by a false voice or face, and false information.

Use it as a list of questions for your own risk assessment, and keep the answers.

## Hong Kong

**HKMA circular, August 2025.** The [annex](https://brdr.hkma.gov.hk/chi/doc-ldg/docId/getPdf/20250825-2-TC/20250825-2-TC.pdf) describes good practice for remote onboarding against deepfakes:

- check the security of the phone
- ask for random movements in the liveness step
- use deepfake detection
- watch for suspicious patterns after the account is open

The [Hong Kong cases](../attacks/incidents.md#hong-kong-2025-faces-blended-into-id-photos) show why the last point and the check of lost ID cards matter.

## Ten questions for any other country

1. Is onboarding from a distance allowed for your product and licence?
2. Does it need an agent on a video call, or may it run without one?
3. Is liveness named? Active or passive?
4. Which documents and which chips or databases may or must you use?
5. Are there limits for the amount or the type of account?
6. Where may images and recordings be stored, and for how long?
7. Which consent or notice is needed for biometric data?
8. Must there be another way for people who refuse or cannot use it?
9. Who must be told about an incident, and how fast?
10. Which tests or reports does the supervisor want to see?

Write the answers into one table for all your countries, with a date and a name for each. Check it twice a year.

<div class="pb-next" markdown>
[Privacy](privacy.md)
[Incident response](../operations/incident-response.md#who-may-need-to-know)
[Standards map](standards-map.md)
</div>
