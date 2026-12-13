# BeefTV CanvasPro

[中文](README.md)

[**Download installers and model pack**](#downloads)

An independently maintained CanvasPro build based on [BeefTV v2.6.3 stable](https://github.com/glanderness/BeefTV/releases/tag/v2.6.3).

<a id="downloads"></a>

## Downloads by platform

| Platform or file | Download |
| --- | --- |
| Windows x64 | [Windows installer](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.11/BeefTV-CanvasPro-v2.6.11-windows-amd64-20261213-setup.exe) |
| macOS Apple silicon | [Apple silicon DMG](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.11/BeefTV-CanvasPro-v2.6.11-darwin-arm64-20261213.dmg) |
| macOS Intel | [Intel DMG](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.11/BeefTV-CanvasPro-v2.6.11-darwin-amd64-20261213.dmg) |
| 533-model catalog | [Complete JSON model pack](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.11/20261213-voices-v1-pack1.json) |
| Catalog maintenance guide | [Engine 5 maintenance Skill](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.11/beeftv-model-pack-maintenance-engine5.zip) |

See the [v2.6.11 release](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/v2.6.11) for all files, corresponding source and SHA256 checksums.

## Install and update

1. Save your work. For a first installation, run the Windows installer or drag BeefTV from the matching DMG into Applications.
2. Enter your own CanvasPro API key in Model Settings to load available models.
3. Existing users with online updates enabled can check for an application update in the sidebar. After installing v2.6.11, open Model Settings, check online catalog updates, preview and apply to enable music, speech and the voice library. Manual JSON import is also available.

Upgrades preserve projects, media, task history, keys, download proxies, ComfyUI and imported packs. Running tasks retain their original protocol snapshots. Application and catalog updates use separate signed channels. Checking a pack does not apply it automatically; rollback is available. Engine 5 packs require an application upgrade first. Refreshing models does not replace the active pack.

## Capabilities

- Includes 533 models: 35 text, 62 image, 434 video and 2 audio. Retains CanvasPro protocols, multi-image editing, reference uploads, ComfyUI and download proxies.
- Music and speech nodes support declarative controls, a searchable and filterable voice library, and free public audio samples. All returned tracks are saved and expanded. Interrupted downloads recover the original task without another generation submission.
- Refresh and persist a shared model price catalog in settings. Nodes display the current quote, refresh feedback and a link to verify website prices. Amounts use two decimal places and parameter-based estimates; the service provider's bill is authoritative.
- Upstream BeefTV login, top-up and balance entry points remain removed. Public installers, packs and source contain no user API keys, workspace databases or personal proxy settings.

Windows installers have no purchased code signature. macOS applications are ad hoc signed and not Apple notarized; first launch may require allowing the app in system security settings. Voice previews play public samples without paid synthesis. Release verification did not call paid models.

## License and provenance

Upstream [LICENSE](LICENSE), [NOTICE](NOTICE) and [third-party notices](THIRD_PARTY_NOTICES.md) are retained. Historical MIT portions, BeefTV Source Available License 1.0 portions and third-party components retain their respective terms. Each release includes corresponding custom source, media component source and verification reports.
