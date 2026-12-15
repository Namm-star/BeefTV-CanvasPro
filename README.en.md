# BeefTV CanvasPro

[中文](README.md)

[**Download installers and model pack**](#downloads)

An independently maintained CanvasPro build based on [BeefTV v2.10.0 stable](https://github.com/glanderness/BeefTV/releases/tag/v2.10.0).

<a id="downloads"></a>

## Downloads by platform

| Platform or file | Download |
| --- | --- |
| Android phones and tablets (ARM64) | [Download the 0.1.3 preview APK](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/android-v0.1.3-preview/BeefTV-CanvasPro-Android-0.1.3-preview-arm64-v8a.apk) · [Release notes and source](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/android-v0.1.3-preview) |
| Windows x64 | [Windows installer](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.10.0/BeefTV-CanvasPro-v2.10.0-windows-amd64-20261214-setup.exe) |
| macOS Apple silicon | [Apple silicon DMG](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.10.0/BeefTV-CanvasPro-v2.10.0-darwin-arm64-20261214.dmg) |
| macOS Intel | [Intel DMG](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.10.0/BeefTV-CanvasPro-v2.10.0-darwin-amd64-20261214.dmg) |
| 532-model catalog | [Complete JSON model pack](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/models-20261215-suanli-kling45-pack1/20261215-suanli-kling45-pack1.json) |
| Catalog maintenance guide | [Engine 5 maintenance Skill](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.10.0/beeftv-model-pack-maintenance-engine5.zip) |

See the [v2.10.0 release](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/v2.10.0) for desktop files, corresponding source and SHA256 checksums.

### Update models online

Windows, macOS, Android phones and tablets share a signed model catalog. Open Model Settings on desktop or Settings on Android. Under Model pack, check for updates, review the changes and apply them on each device. Your saved key stays on the device and determines which models you can use. Compatible additions require no reinstall. If prompted for a newer engine, update the app on that device first.

## Install and update

### Android preview

For ARM64 phones and tablets running Android 9 or later, download the APK above for your first installation or to upgrade from 0.1.2 or earlier. Install over the existing app to preserve your local data. Enter your own CanvasPro API key in Settings.

Starting with 0.1.3, use Settings → App updates to check for and download new releases. Once verification completes, tap Install update and confirm in Android. Model catalogs update separately. The preview supports image, video, audio and text creation. The desktop infinite canvas is unavailable on mobile.

### Desktop

1. Save your work. For a first installation, run the Windows installer or drag BeefTV from the matching DMG into Applications.
2. Enter your own CanvasPro API key in Model Settings to load available models.
3. Check for an application update in the sidebar. If you already use `20261215-suanli-kling45-pack1`, keep your current catalog. For older catalogs, preview and apply the update in Model Settings or import the JSON file manually.

Upgrades preserve projects, media, task history, keys, download proxies, ComfyUI and imported packs. Running tasks retain their original protocol snapshots. Application and catalog updates use separate signed channels. Checking a pack does not apply it automatically. Rollback is available. Engine 5 packs require an application upgrade first. Refreshing models does not replace the active pack.

## Capabilities

- Work with multiple projects and windows. Image and video nodes warn about reference counts and the server validates submissions. The release fixes missing single audio results, omitted dubbed tracks on translated videos and empty items during partial recovery.
- The [online catalog](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/models-20261215-suanli-kling45-pack1) includes 532 models, with 37 text, 62 image, 431 video and 2 audio models. The app retains CanvasPro protocols, multi-image editing, reference uploads, ComfyUI and download proxies.
- Music and speech nodes support declarative controls, a searchable and filterable voice library, and free public audio samples. All returned tracks are saved and expanded. Interrupted downloads recover the original task without another generation submission.
- Refresh and persist a shared model price catalog in settings. Nodes display the current quote, refresh feedback and a link to verify website prices. Amounts use two decimal places and parameter-based estimates. The service provider's bill is authoritative.
- Upstream BeefTV login, top-up and balance entry points remain removed. Public installers, packs and source contain no user API keys, workspace databases or personal proxy settings.

Windows installers are unsigned. macOS applications are ad hoc signed and not Apple notarized. First launch may require allowing the app in system security settings. Voice previews play public samples without paid synthesis. Release verification did not call paid models.

## License and provenance

Upstream [LICENSE](LICENSE), [NOTICE](NOTICE) and [third-party notices](THIRD_PARTY_NOTICES.md) are retained. Historical MIT portions, BeefTV Source Available License 1.0 portions and third-party components retain their respective terms. Each release includes corresponding custom source, media component source and verification reports.
