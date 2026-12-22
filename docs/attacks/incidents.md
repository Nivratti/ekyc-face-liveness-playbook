# Real incidents

Public cases with a source. They show where real systems broke, and it is not always the model.

<div class="pb-grid-table" markdown>

| Case | In front of the camera | Camera and device | ID photo | Lost ID accepted |
|---|---|---|---|---|
| China, 2018 to 2020 | | Broke here { .pb-c-bad } | | |
| Hong Kong, 2023 | | Broke here { .pb-c-bad } | | Broke here { .pb-c-bad } |
| Indonesia, 2024 to 2025 | | Attacked here { .pb-c-warn } | | |
| Hong Kong, 2025 | | | Broke here { .pb-c-bad } | Broke here { .pb-c-bad } |

</div>

Nobody simply held up a photo in these cases. That does not make simple attacks harmless: they rarely reach the news.

## China, 2018 to 2020: videos made from photos

Two men bought face photos and turned them into short videos. A modified phone sent these videos to the tax authority's identity check in place of the camera image. With the false identities they issued fake tax invoices worth about 500 million yuan (76 million US dollars). They were charged in Shanghai in January 2021.

- **What failed:** the capture path. The system trusted the phone.
- **Lesson:** movement does not prove that a person is there. Check where the image comes from.
- **Sources:** [The Register](https://www.theregister.com/2021/03/31/tax_scammers_fool_ai_facial_recognition), [Biometric Update](https://www.biometricupdate.com/202103/hackers-spoofed-biometric-authentication-videos-to-steal-millions-in-china)

## Hong Kong, 2023: stolen ID cards and face swaps

Police arrested six people who had used eight stolen ID cards for up to 90 loan applications and 54 bank accounts. In at least 20 online applications they used a face swap to imitate the person on the card. Police said that the face swap succeeded once.

- **What failed:** ID cards that were reported lost still worked, and one face swap passed.
- **Lesson:** most of these applications used no AI at all. Check lost documents, and limit how often one ID can apply.
- **Sources:** [The Standard](https://www.thestandard.com.hk/news/article/207493/Six-arrested-for-defrauding-HK200000-using-deepfake-face-swap-program), [The Star](https://thestar.com.my/news/nation/2023/12/06/hk-cops-encounter-fraud-syndicate-that-used-ai-generated-images)

## Indonesia, 2024 to 2025: virtual cameras at scale

The security company Group-IB found more than 1,100 attempts to pass the selfie check of a loan app with deepfake images. The attackers used virtual camera software to feed them in. From January to August 2025 it counted 8,065 such attempts against one institution.

- **What was attacked:** the camera and device, again and again, with shared tools.
- **Lesson:** treat injection as a campaign. Link sessions by device, background and face, and not only case by case.
- **Sources:** [Group-IB](https://www.group-ib.com/blog/deepfake-fraud), [Biometric Update](https://www.biometricupdate.com/202601/deepfake-as-a-service-revolutionizing-biometrics-spoofing-and-identity-fraud-report)

## Hong Kong, 2025: faces blended into ID photos

Eight people were arrested after 44 applications for bank accounts with at least 21 ID cards that had been reported lost. They had blended their own facial features into the ID photos. Thirty of the 44 applications passed.

- **What failed:** the ID photo and the check for lost cards. Liveness and face match saw a real person who matched the picture.
- **Lesson:** a better liveness model would not have helped. [Check the ID photo at its source](deepfakes.md#a-blended-photo-on-the-id).
- **Sources:** [South China Morning Post](https://www.scmp.com/news/hong-kong/law-and-crime/article/3307159/hong-kong-police-arrest-8-over-deepfake-scams-bypassing-bank-security-checks), [Frank on Fraud](https://frankonfraud.com/ai-deepfakes-merged-scammers-faces-on-stolen-identities/)

!!! note "Why there are no global loss figures here"
    Many numbers about identity fraud are repeated without a source that can be checked. This playbook leaves them out. Use [your own figures](../planning/business-case.md) for a business case.

<div class="pb-next" markdown>
[Attack map](attack-map.md)
[Incident response](../operations/incident-response.md)
</div>
