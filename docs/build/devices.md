# Devices and browsers

One model behaves differently on every channel, because the camera, the controls and the attacks differ.

<div class="pb-grid-table pb-grid-table--dense" markdown>

| | Android app | iOS app | Mobile browser | Desktop browser | Kiosk |
|---|---|---|---|---|---|
| Control over the camera | Good { .pb-c-ok } | Good { .pb-c-ok } | Little { .pb-c-warn } | Little { .pb-c-warn } | Full { .pb-c-ok } |
| Proof of a genuine app and device | Play Integrity { .pb-c-ok } | App Attest { .pb-c-ok } | None { .pb-c-bad } | None { .pb-c-bad } | You own it { .pb-c-ok } |
| Typical front camera | Very mixed { .pb-c-warn } | Good and similar { .pb-c-ok } | As the phone { .pb-c-warn } | Often poor { .pb-c-bad } | Your choice { .pb-c-ok } |
| Main risk | Virtual camera, cheap cameras | Jailbroken phones | Replaced stream | Virtual camera, large screens | Tampering, masks |
| Start with | Hybrid | Hybrid | Passive plus random light | Strictest limits, or move to the phone | Near-infrared camera |

</div>

## Notes for each channel

=== "Android"

    - Use CameraX or Camera2. The old Camera API is deprecated.
    - Wait until light and focus are stable, and drop the first frames.
    - Brands process images differently. Test cheap phones from several brands.
    - Request a Play Integrity token with your one-time value, and check it on your server.
    - Treat root and hooking checks as signals. They can be hidden.
    - Keep large models on the server. Phones with little memory stop heavy apps.

=== "iOS"

    - Cameras are more uniform, but test the oldest model that you support.
    - Models with Face ID have a front depth sensor. Use it as a bonus only.
    - Use App Attest to show that the request comes from your genuine app.
    - Explain why you need the camera before the system asks for permission.
    - Block simulators in production builds.

=== "Browser"

    - The camera (`getUserMedia`) works only over HTTPS.
    - Ask for the size you need, then check what you received. Browsers can return less.
    - You cannot control focus and exposure reliably.
    - A camera name is only text. It is a hint and never proof.
    - Browsers inside social media apps often block the camera. Detect this and ask the person to open the page in the normal browser.
    - Show how to allow the camera after somebody has refused it.

=== "Kiosk"

    - Choose the camera yourself: colour plus near-infrared, and depth if masks are a risk.
    - Fix the distance and the light, so that quality checks can be strict.
    - Lock the software, update it centrally and watch for tampering.
    - Make the camera reachable for people in wheelchairs, and keep the queue out of the picture.

## Choose the test phones from your own traffic

1. List the phone models of your customers by number of sessions.
2. Take the models that cover 80% of them.
3. Add the cheapest five, the oldest supported system version and one phone per brand with strong beauty filters.
4. Repeat every six months.

| Test on every phone | Look for |
|---|---|
| Good light, dim light, light from behind | Refused genuine people |
| Best print and best screen attack | Accepted attacks |
| Permission refused, call during capture, app in the background | Broken flow |
| Slow network, lost network | Timeouts that end in a pass |
| New system version | Changed camera image |

Record the phone model, system version, app version and camera with every session. Without them you cannot find a problem that affects one model only.

<div class="pb-next" markdown>
[Capture and quality](capture.md)
[Injection in a browser](../attacks/injection.md#in-a-browser)
[Monitoring](../operations/monitoring.md)
</div>
