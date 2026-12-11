# BeefTV CanvasPro

[English](README.en.md)

[**下载安装包与配置文件**](#downloads)

基于 [BeefTV v2.6.3 稳定版](https://github.com/glanderness/BeefTV/releases/tag/v2.6.3) 的 CanvasPro 定制版。本仓库由独立维护者发布，不代表上游官方发行。

<a id="downloads"></a>

## 分平台下载

| 系统或文件 | 下载 |
| --- | --- |
| Windows x64 | [Windows 安装包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.9/BeefTV-CanvasPro-v2.6.9-windows-amd64-20261210-setup.exe) |
| macOS Apple 芯片 | [Apple 芯片安装包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.9/BeefTV-CanvasPro-v2.6.9-darwin-arm64-20261210.dmg) |
| macOS Intel | [Intel 安装包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.6.9/BeefTV-CanvasPro-v2.6.9-darwin-amd64-20261210.dmg) |
| 528 款在线模型配置 | [完整 JSON 配置包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/models-20261211-suanli-six-add-twenty-update-v1-pack1/20261211-suanli-six-add-twenty-update-v1-pack1.json) |

完整文件、SHA256 校验和与验收说明见 [发布页](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/v2.6.9)。

## 安装与升级

1. 保存画布并退出旧版 BeefTV。Windows 运行安装程序；Mac 打开对应芯片的 DMG，将 BeefTV 拖入「应用程序」。
2. 在「模型配置」填写自己的 CanvasPro API Key，自动读取可用型号。
3. 已导入的模型配置包继续优先使用。在「模型配置 → 模型配置包」点击「在线检查更新」，预览后应用；也可预览内置更新或导入本页 JSON。旧客户端会提示先升级到 v2.6.9，再更新引擎 4 配置。刷新型号只读取当前配置覆盖的型号。

本版内置执行引擎 4 和 523 款模型：文字 34、图片 62、视频 427。升级保留已有 Key、项目、历史任务、下载代理、ComfyUI 设置和已导入的配置包；运行中的任务沿用原协议快照。

从 v2.6.4 起，左下角更新按钮可检查、下载并安装定制版更新。旧版曾关闭更新功能，需要先手动安装本版一次；以后无需重复下载安装包。安装前会保存当前工作，支持断点续传和安装失败回滚。

## v2.6.9 更新与结果取回

程序升级后会提示尚未应用的内置模型配置，预览并应用后同步型号；安装包与在线配置源同步提供含 T香蕉3 的 523 款目录。相同配置仅有排版变化时不会反复提示更新，也不会覆盖真实的上一版回退记录。

修复任务已成功但无法取回图片的问题：使用原任务号查询受保护的制品列表并下载全部结果，旧任务也可继续取回，无需重新生成。

## 定制功能

- CanvasPro 原生模型配置、协议适配、多图编辑和文档维护的 JSON 模型包。
- 即梦等已适配协议的临时素材上传、原任务查询与结果取回；下载恢复不会再次提交生成。
- 可开关的结果下载代理、下载测速、模型搜索与直连 ComfyUI 修正。
- 接入 v2.6.3 的 Agent、画布改进、任务副作用队列及磁盘流式视频下载。
- 官方 BeefTV 登录、余额、充值、账户连接和自动恢复入口继续移除。在线更新只读取本仓库，使用独立签名并校验下载包。

Windows 安装包未做代码签名。macOS 包使用 ad hoc 签名，未做 Apple Developer ID 签名或公证，首次打开可能需要在「隐私与安全性」中允许。安装包、配置包和公开源码不包含用户的 API Key、工作区数据库或个人代理配置；模型调用由用户选择的 API 服务结算。

取回失败时优先使用原任务的「继续取回」。单独导入模型配置包只更新型号和协议数据，不会升级程序逻辑。

## 许可证与来源

保留上游 [LICENSE](LICENSE)、[NOTICE](NOTICE) 和 [第三方声明](THIRD_PARTY_NOTICES.md)。历史 MIT 部分、BeefTV Source Available License 1.0 部分及第三方组件分别保留原条款。对应定制源码与媒体组件源码链接随发布页和应用内声明提供。


## 维护发布

只有包含三个平台更新 ZIP 和签名清单 `desktop-update.json` 的完整桌面版本才能标记为 latest。单独发布模型配置包时不要标记 latest，以免中断程序的更新检查。签名流程位于 Actions 的 “Sign CanvasPro desktop update”，私钥保留在仓库 Secret 中，不进入应用或源码包。

## 在线模型配置更新

当前在线包为 `20261211-suanli-six-add-twenty-update-v1-pack1`，共 528 款（文字 34、图片 62、视频 432）。新增 6 款视频、移除 1 个停止新提交的旧型号，同步 20 款模型计费说明，保留 T香蕉3 与原任务制品取回。v2.6.9 用户在线检查、预览并应用即可。

从 v2.6.5 起，在「模型配置 → 模型配置包」点击「在线检查更新」，查看新增、移除和变更的模型，再点击「应用更新」。检查不会自动修改配置；应用后沿用当前 API Key，无需重启，运行中的任务继续使用原协议快照。需要时可回退上一版，手动导入仍然可用。

程序更新与模型包更新使用独立通道。v2.6.4 用户可先从左下角更新程序到 v2.6.9，之后常规模型和协议参数调整只需更新模型包。需要新执行能力的配置包会提示先升级程序。

维护者将完整 JSON 上传为本仓库不可变的 Release 附件，然后运行 Actions 的 [Publish signed model configuration](https://github.com/Namm-star/BeefTV-CanvasPro/actions/workflows/publish-model-pack.yml)，填写附件所在标签、JSON 文件名、已审核的 SHA-256 和更新说明。流程使用固定版本校验器和既有签名密钥，原子更新 `model-packs/latest.json`；相同版本不能替换为不同内容。独立模型包发布不能标为桌面 latest。

## v2.6.8 单任务多图片结果

一次图片任务返回的所有结果分别保存并展开到画布，保留 JPEG 和 PNG 透明度。下载中断后继续原任务，已保存结果不重复下载。内置含 `T香蕉3` 的 523 款模型配置。已有工作区升级后，可在模型配置页预览并应用本版内置配置。

## v2.6.7 参考图上传修复

JPEG 参考图直接保留原始内容，上传时文件名与实际格式保持一致，无需手动转为 PNG。安装包内置最新 522 款模型配置与使用文档，保留在线更新、下载代理和 ComfyUI 设置。

## v2.6.6 提交状态修复

确认未发送的请求可重新生成；已有上游任务号或有效恢复记录时继续取回。未取得任务号、也没有查询依据时，停止自动取回并提示核对模型服务后台，确认可能再次计费后才创建新任务。画布、节点详情、任务状态和创作页使用一致结论，不再同时显示相反的重试提示。

本版内置已发布的 452 款模型配置包，模型包仍可独立在线更新。升级保留已有项目、密钥、下载代理、ComfyUI 连接和已导入的配置包。
