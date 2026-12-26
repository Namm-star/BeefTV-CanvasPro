# BeefTV CanvasPro

[English](README.en.md)

[**下载安装包与配置文件**](#downloads)

基于 [BeefTV v2.11.4 稳定版](https://github.com/glanderness/BeefTV/releases/tag/v2.11.4) 的 CanvasPro 定制版，由独立维护者发布。

<a id="downloads"></a>

## 分平台下载

| 系统或文件 | 下载 |
| --- | --- |
| Android 手机 / 平板（ARM64） | [下载 0.1.4 预览版 APK](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/android-v0.1.4-preview/BeefTV-CanvasPro-Android-0.1.4-preview-arm64-v8a.apk) · [更新说明与源码](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/android-v0.1.4-preview) |
| Windows x64 | [Windows 安装包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.11.7/BeefTV-CanvasPro-v2.11.7-windows-amd64-20261226-setup.exe) |
| macOS Apple 芯片 | [Apple 芯片安装包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.11.7/BeefTV-CanvasPro-v2.11.7-darwin-arm64-20261226.dmg) |
| macOS Intel | [Intel 安装包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.11.7/BeefTV-CanvasPro-v2.11.7-darwin-amd64-20261226.dmg) |
| 571 款模型配置 | [完整 JSON 配置包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/models-20261225-suanli-b214-v1-pack1/20261225-suanli-b214-v1-pack1.json) |
| 配置维护规范 | [引擎 5 维护 Skill](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.11.7/beeftv-model-pack-maintenance-engine5.zip) |

桌面版完整文件、对应源码与 SHA256 校验和见 [v2.11.7 发布页](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/v2.11.7)。

### 在线更新模型

Windows、macOS、Android 手机和平板共用一份签名模型配置包。桌面端打开「模型配置」，安卓端打开「设置」，在「模型配置包」下点「在线检查更新」，预览变化后确认应用。每台设备分别操作，保留本机 Key，可用型号以该 Key 的权限为准。仅新增兼容型号时无需重装。若提示需要更高版本的引擎，请先更新对应设备上的应用。

## 安装与更新

### 安卓预览版

适用于 Android 9 及以上的 ARM64 手机和平板。首次安装或从 0.1.2 及更早的版本升级时，下载上方 APK，按系统提示安装。已有用户请直接覆盖安装，卸载会清除本地数据。打开「设置」填写自己的 CanvasPro API Key。

从 0.1.3 起，可在「设置 → 应用更新」检查并下载新版，校验完成后点击「安装更新」并按系统提示确认。模型配置包单独更新。移动端提供图片、视频、音频和文字创作，暂不支持桌面版无限画布。

### 桌面版

**桌面版 v2.11.7 修复了异步图片任务的失败提示。** 断网后可沿用原任务号继续取回。若服务端确认失败，请在任务详情查看原因。重新生成会提交新任务，费用状态不明时请先核对账单。

首次打开旧版助手会话时，应用会先在数据目录的 `backups/sessions-pre-v3` 下保存并校验数据库副本，再升级该会话。备份失败时请检查磁盘空间和目录权限后重试。备份含对话内容，请妥善保管。

Agent 的自动执行预算以 CanvasPro 积分计算。按 Token 计费或无法估价的生成任务需单独确认。Agent 对话另行计费，不占用生成预算。使用早期人民币预算的用户请重新设置积分额度。

**首次升级前请保存画布，退出原版和旧版，并为工作区副本留出磁盘空间。** 从 v2.11.2 起，定制版使用独立的 `BeefTV-CanvasPro` 数据目录。首次启动时，若尚无定制版工作区，程序会从原目录或对应的存储盘复制工作区并升级副本。请接好原存储盘，保留原数据库。未保存的窗口草稿不会复制。两份工作区之后分别保存。

1. 保存当前工作。首次安装运行 Windows 安装程序，或将对应芯片 DMG 中的 BeefTV 拖入「应用程序」。
2. 在「模型配置」填写自己的 CanvasPro API Key，读取可用型号。
3. 已支持在线更新的用户可从侧栏检查程序更新。已使用 `20261225-suanli-b214-v1-pack1` 的用户无需重新导入。旧配置可在「模型配置 → 在线检查更新」中预览并应用，也可以手动导入完整 JSON。

升级保留项目、素材、历史任务、Key、下载代理、ComfyUI 和已导入配置。运行中任务保留原协议。程序与配置包使用独立签名更新通道，检查配置不会自动应用，支持回退上一版。已支持引擎 5 的版本可以直接更新本次配置包。刷新型号不会替换当前配置。

## 当前能力

- 精选模板按分类浏览，封面按需加载。可导入画布结构及模板提供的素材和提示词。只有成片的模板可用作助手改编参考。
- 支持多项目和多窗口创作。3D 导演片场支持最长 45 秒的单镜或多镜连贯导出。
- [在线配置包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/models-20261225-suanli-b214-v1-pack1)收录 571 款模型，包括文字 39、图片 62、视频 468、音频 2。保留 CanvasPro 协议、多图编辑、参考素材上传、ComfyUI 与下载代理。
- 音乐与语音节点支持声明式参数，音色库可搜索、筛选并免费试听公开样音。多曲目全部保存并展开。结果中断后继续原任务取回，不重发生成。
- 设置中统一刷新并缓存模型价格，节点显示当前报价、刷新反馈和网页核价入口。金额保留两位小数，按参数预估。最终以服务商实际账单为准。
- 官方 BeefTV 登录、充值与余额入口继续移除。公开安装包、配置包和源码不含用户 Key、工作区数据库或个人代理设置。

Windows 安装包未签名。macOS 应用采用临时签名，未经 Apple 公证，首次打开可能需在系统安全设置中允许。音色试听播放公开样音，不发起付费合成。本次发布验证未调用付费模型。

## 许可证与来源

保留上游 [LICENSE](LICENSE)、[NOTICE](NOTICE) 和[第三方声明](THIRD_PARTY_NOTICES.md)。历史 MIT 部分、BeefTV Source Available License 1.0 部分及第三方组件分别遵循原条款。对应定制源码、媒体组件源码和验证报告随发布提供。
