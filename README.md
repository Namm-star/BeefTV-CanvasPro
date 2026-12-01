# BeefTV CanvasPro

[English](README.en.md)

BeefTV 的 CanvasPro 修改版 Windows、macOS 安装包与模型配置包。上游项目为 [glanderness/BeefTV](https://github.com/glanderness/BeefTV)，本仓库由独立维护者发布修改版，不代表上游官方发行。

[下载安装包与配置文件](https://github.com/Namm-star/BeefTV-CanvasPro/releases/latest)

| 系统 | 下载 |
| --- | --- |
| macOS Apple 芯片（M 系列） | [Apple 芯片安装包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.2.5-canvaspro.20261201-macos/BeefTV-CanvasPro-v2.2.5-darwin-arm64-20261201.dmg) |
| macOS Intel | [Intel 安装包](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.2.5-canvaspro.20261201-macos/BeefTV-CanvasPro-v2.2.5-darwin-amd64-20261201.dmg) |
| Windows x64 | [Windows 安装包与说明](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/v2.2.5-canvaspro.20261124) |
| 模型配置（421 款） | [下载最新完整 JSON](https://github.com/Namm-star/BeefTV-CanvasPro/releases/download/v2.2.5-canvaspro.20261201-macos/20261130-suanli-v2-pack1.json) |

Mac 用户打开对应架构的 DMG，将 BeefTV 拖入「应用程序」。Mac 包内置 421 款模型，保留配置包导入、协议适配、结果下载代理、ComfyUI 和任务取回修复，并修正明确直连设置与系统代理的冲突。应用使用 ad hoc 签名，未做 Apple Developer ID 签名或公证；首次打开可能需要在系统「隐私与安全性」中手动允许。原生构建与安装测试范围见 [Mac 发布说明](https://github.com/Namm-star/BeefTV-CanvasPro/releases/tag/v2.2.5-canvaspro.20261201-macos)。

## 安装与更新

1. 在 Release 中下载 `BeefTV-v2.2.5-windows-amd64-failure-classification-20261124-setup.exe`，保存画布、退出 BeefTV 后运行安装程序。
2. 在「模型配置」中填写自己的 CanvasPro API Key。
3. 老用户升级后，如仍显示旧配置包，在「模型配置 → 模型配置包」预览并应用内置更新，或导入本次 Release 附带的 JSON 文件。

Windows 安装包支持 x64，未做代码签名。所有安装包与公开配置不包含用户 API Key、项目、数据库或代理设置；模型调用由所选 API 服务按其规则收费。

## 本版变化

- 按实际阶段区分未发送、提交结果未知、生成失败和结果取回失败。代理 TLS 握手及连接超时有未发送证据时可重试；已提交任务保留原任务保护。
- 图片、视频和音频下载失败统一提示继续取回，保留原任务号。下载权限、超时和中断不再误报为模型 Key 错误或用户取消；明确的鉴权、额度、审核、参数和本地存储原因继续保留。
- 排查信息显示直连或代理以及 DNS、TLS、等待响应等实际连接阶段，并区分原任务查询和结果下载。
- 修复异步图片生成完成后，制品下载失败被误报为“模型服务不可用”的问题。保留原任务号，使用原任务冻结的协议继续查询和取回；下载恢复不再次提交生成。
- 补齐配置包异步图片的恢复路径，并允许有原任务编号及有效查询协议的历史“无法取回”结论重新查询。原任务明确失败时结束恢复，返回任务号不一致时停止取回。
- 修复多张参考素材准备时提前报“缺少有效 HTTPS 地址”的问题：等待整组完成后再取得链接并提交生成，保留参考素材顺序。
- 移除上游 BeefTV 登录、余额、充值、官方账户连接与自动恢复入口。侧栏提供工作台设置和本修改版发布页，旧登录及充值接口不可用。
- 关闭上游应用自动更新，后续版本从本仓库 Release 下载，避免安装回带有上游账户模块的官方版本。
- 基于 BeefTV v2.2.5，保留 CanvasPro 原生模型配置、协议适配、结果下载代理和 ComfyUI 接入修正。
- Windows 安装包内置执行引擎 3 和 393 款模型；Mac 安装包内置最新 421 款：文字 33、图片 60、视频 328。Windows 用户也可导入最新 JSON 更新模型目录。
- 为已适配的即梦系列增加临时参考素材上传，支持批次创建、上传、状态查询及恢复；本地参考素材无需另配图床。
- 现有导入配置保持有效，可手动应用内置更新；运行中的任务继续使用原有协议快照。
- 提供模型配置维护 Skill，后续可按最新 API 文档生成可导入的 JSON 配置包。

Windows 构建提交为 `dd6e667`，内置模型包为 `20261123-suanli-v1-pack1`；Mac 构建源码提交为 `e98632f`，内置模型包为 `20261130-suanli-v2-pack1`。已有导入配置不会被安装程序自动覆盖，需要在模型配置中应用内置更新或导入最新 JSON。升级会保留 CanvasPro 和其他自带 Key 的服务连接；原先使用上游官方账户的节点需要改选自带 Key 的模型服务。

出现取回错误时，优先对原任务点击「继续取回」，不要直接重新生成。此修复需要更新程序，单独导入模型配置包不会更新取回逻辑。

## 文件校验

Release 附带 `SHA256SUMS.txt`。在 PowerShell 中使用 `Get-FileHash -Algorithm SHA256 <文件路径>`，与文件中的校验值比较。

## 许可证与来源

发行保留上游的 [LICENSE](LICENSE)、[NOTICE](NOTICE) 和 [第三方声明](THIRD_PARTY_NOTICES.md)。历史 MIT 部分、BeefTV Source Available License 1.0 部分及第三方组件分别保留原有条款，详见这些文件。
