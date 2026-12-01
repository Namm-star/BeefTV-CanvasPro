# BeefTV CanvasPro

[中文](README.md)

Windows and macOS installers and model packs for a CanvasPro-modified build of [BeefTV](https://github.com/glanderness/BeefTV). This repository is independently maintained and is not an official upstream release.

[Download the installer and configuration](https://github.com/Namm-star/BeefTV-CanvasPro/releases/latest)

| Platform | Download |
| --- | --- |
| macOS Apple silicon | [Apple silicon DMG](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.2.5-canvaspro.20261201-macos/BeefTV-CanvasPro-v2.2.5-darwin-arm64-20261201.dmg) |
| macOS Intel | [Intel DMG](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.2.5-canvaspro.20261201-macos/BeefTV-CanvasPro-v2.2.5-darwin-amd64-20261201.dmg) |
| Windows x64 | [Windows installer and notes](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/v2.2.5-canvaspro.20261124) |
| Model pack (421 models) | [Latest complete JSON](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.2.5-canvaspro.20261201-macos/20261130-suanli-v2-pack1.json) |

On macOS, open the DMG for your processor and drag BeefTV into Applications. The Mac build includes 421 models and retains model-pack imports, protocol adapters, result-download proxy settings, ComfyUI and original-task recovery. It also fixes explicit universal proxy bypass being combined with system proxy settings. The app is ad hoc signed, without Apple Developer ID signing or notarization; the first launch may require manual approval in Privacy & Security. See the [Mac release notes](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/v2.2.5-canvaspro.20261201-macos) for the native build and installation verification scope.

The build is based on BeefTV v2.2.5 and preserves CanvasPro model packs, protocol mappings, result-download proxy settings and ComfyUI fixes. Engine 3 adds asynchronous temporary reference-media uploads for the adapted Jimeng protocols. The Windows installer bundles 393 models. The Mac installer bundles the latest 421 models: 33 text, 60 image and 328 video. Windows users can also import the latest JSON to update their model catalog.

Failures now retain their execution phase. A connection or proxy TLS failure proven to occur before dispatch allows retry; uncertain submissions retain original-task protection. Image, video and audio download failures keep the original task ID and offer continued retrieval instead of reporting a model-key failure or user cancellation. Explicit authentication, quota, moderation, parameter and local-storage failures retain their specific causes. Diagnostics identify direct or proxy transport and its DNS, TLS, request or response phase.

This release fixes completed asynchronous images being reported as model-service failures when artifact downloads fail. Recovery queries the original task using its frozen protocol and downloads its output without submitting generation again. Historical unrecoverable conclusions can be rechecked when the exact original task ID and query protocol remain available. Explicit generation failure ends recovery, and a mismatched returned task ID stops retrieval.

This hotfix waits until the entire reference-media batch is complete before validating its temporary HTTPS URLs and submitting generation. It fixes premature failures when individual items are ready but the batch has not published its URLs, while preserving the original reference order.

The current distribution removes upstream BeefTV login, balance, top-up, official-account connections and automatic account recovery. Legacy login and payment endpoints are unavailable. Upstream application auto-updates are disabled; download subsequent modified builds from this repository's releases.

The Windows installer targets x64 and is unsigned. All installers contain no user API keys, workspace databases or proxy settings. Model services require your own credentials and may charge for requests.

After upgrading, existing imported model packs remain active until replaced. Preview and apply the bundled update in model settings, or import the JSON attached to the release. Running tasks retain their original protocol snapshots.

For Windows, download `BeefTV-v2.2.5-windows-amd64-failure-classification-20261124-setup.exe`, save your canvas and exit BeefTV before installing. Windows build commit: `dd6e667`, bundled pack: `20261123-suanli-v1-pack1`. Mac source commit: `e98632f`, bundled pack: `20261130-suanli-v2-pack1`. Existing imported packs remain active until you apply the bundled update or import a newer JSON. Verify release assets with `SHA256SUMS.txt`. Existing CanvasPro and other user-key connections are retained. Nodes configured with the retired upstream account require a different model service.

For a retrieval failure, use Continue retrieval on the original task before considering regeneration. The recovery fix requires updating the application; importing the model pack alone does not update execution logic.

See [LICENSE](LICENSE), [NOTICE](NOTICE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for upstream attribution and the applicable scoped licenses.
