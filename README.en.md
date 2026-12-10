# BeefTV CanvasPro

[中文](README.md)

[**Download installers and model pack**](#downloads)

An independently maintained CanvasPro build based on [BeefTV v2.6.3 stable](https://github.com/glanderness/BeefTV/releases/tag/v2.6.3). This is not an official upstream distribution.

<a id="downloads"></a>

## Downloads by platform

| Platform or file | Download |
| --- | --- |
| Windows x64 | [Windows installer](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.8/BeefTV-CanvasPro-v2.6.8-windows-amd64-20261210-setup.exe) |
| macOS Apple silicon | [Apple silicon DMG](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.8/BeefTV-CanvasPro-v2.6.8-darwin-arm64-20261210.dmg) |
| macOS Intel | [Intel DMG](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.8/BeefTV-CanvasPro-v2.6.8-darwin-amd64-20261210.dmg) |
| Bundled model pack, 523 models | [Complete JSON](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.8/20261210-kr-nano3-v1-pack1.json) |

See the [release page](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/v2.6.8) for all files, SHA256 checksums and verification details.

## Install and upgrade

1. Save your canvas and exit the previous app. Run the Windows installer, or open the DMG for your Mac and drag BeefTV into Applications.
2. Enter your own CanvasPro API key in Model Settings to load the available models.
3. Existing imported packs remain active. To enable the newly bundled models, preview and apply the bundled catalog update in Model Settings, or import this release's JSON. Check Online Updates maintains the separate online catalog.

All installers include engine 3 and 523 models: 34 text, 62 image and 427 video. Upgrades preserve keys, projects, historical tasks, download proxy settings, ComfyUI connections and imported packs. Existing tasks retain their original protocol snapshots.

Starting with v2.6.4, the sidebar update button checks, downloads and installs custom releases. Older builds disabled the updater, so install this bootstrap version manually once. Later updates save current work before installation and support resumable downloads and replacement rollback.

## Custom features

- Native CanvasPro configuration, protocol adapters, multi-image editing and document-maintained JSON model packs.
- Temporary reference-media uploads for adapted protocols, original-task queries and result recovery without submitting generation again.
- Optional result-download proxy, speed testing, model search and direct ComfyUI fixes.
- Upstream v2.6.3 Agent and canvas improvements, task effect outbox and video downloads streamed to disk.
- Upstream BeefTV login, balance, top-up, account connection and automatic account recovery remain removed. Online updates use only this repository, independent signatures and verified downloads.

The Windows installer is unsigned. Mac apps are ad hoc signed without Apple Developer ID signing or notarization; first launch may require approval in Privacy & Security. Public installers, packs and source archives contain no user API keys, workspace databases or personal proxy settings. Model services bill users according to their own terms.

Use Continue Retrieval on the original task when delivery fails. Importing a model pack updates model and protocol data, not application logic.

## License and attribution

Upstream [LICENSE](LICENSE), [NOTICE](NOTICE) and [third-party notices](THIRD_PARTY_NOTICES.md) are retained. Historical MIT material, BeefTV Source Available License 1.0 material and third-party components retain their respective terms. Corresponding custom and media component source links are included with releases and in-app notices.


## Release maintenance

Only complete desktop releases containing all three platform update ZIPs and the signed `desktop-update.json` may be marked latest. Model-pack-only releases must not become latest, or desktop update checks will lose their feed. Use the “Sign CanvasPro desktop update” Actions workflow; its private key stays in a repository Secret and is never bundled with the app or source archive.

## Online model configuration updates

The current online pack is `20261210-aistars-phase3-v1-pack1`: 522 models (34 text, 61 image, 427 video). The new T香蕉3 model is included in the 523-model bundled catalog. Upgrade the application, then preview the bundled catalog update or import the JSON linked on this page.

Starting with v2.6.5, choose Model Configuration → Model Pack → Check Online Updates, review added, removed and changed models, then apply the update. Checking never changes the active configuration. Applying preserves your API key and requires no restart; running tasks keep their frozen protocol snapshots. Rollback and manual JSON import remain available.

Application and model updates have independent channels. Users on v2.6.4 can first upgrade the application to v2.6.8 from the lower-left update button. Routine model and protocol parameter updates then need only a model pack. A pack requiring a newer execution engine asks for an application upgrade.

Maintainers upload the full JSON as an immutable release asset, then run [Publish signed model configuration](https://github.com/Namm-star/BeefTV-CanvasPro/actions/workflows/publish-model-pack.yml) with its release tag, JSON filename, reviewed SHA-256 and short notes. The workflow uses a pinned validator and the existing signing identity, and atomically updates `model-packs/latest.json`. A published version cannot be reused with different content. Model-only releases must not become the desktop latest release.

## v2.6.8 multiple image results per task

All images returned by one task are saved and shown as separate canvas nodes, preserving JPEG bytes and PNG transparency. Interrupted downloads resume the original task without downloading saved results again. Installers bundle 523 models including `T香蕉3`. After upgrading, existing workspaces can preview and apply the bundled catalog in model settings.

## v2.6.7 reference upload fix

JPEG reference uploads retain their original bytes and use a filename matching the actual format. Manual conversion to PNG is unnecessary. Installers bundle the latest 522-model catalog and documentation, preserving online updates, download proxies and ComfyUI settings.

## v2.6.6 submission status fix

Requests confirmed as unsent can be regenerated. Tasks with a provider ID or valid recovery record retain result retrieval. When neither a task ID nor a recovery path is available, automatic retrieval stops and users are asked to check their provider records. A new generation requires confirmation that another charge may occur. Canvas nodes, inspectors, task status and creation messages now share the same conclusion.

This release bundles the published 452-model pack and retains independent online model updates. Upgrades preserve projects, API keys, download proxies, ComfyUI connections and imported packs.
