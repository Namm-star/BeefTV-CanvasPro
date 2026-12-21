# 拾光生图 · Photoshop Mac 版 1.2.3 公开内测

**本版尚未在 Mac 真机上完成安装和生图验证。** 批量管理已在 Windows 上用 WebKit 和 Chromium 测试，上游响应由本地模拟。建议用测试文档或副本体验。

## 从 1.2.2 升级

在「设置 → 拾光生图插件」点击「检查插件更新」。校验通过后会下载适合当前架构的 ZIP 并在访达中定位。请等在途任务结束，保存工作、退出 Photoshop，完整解压后按下方步骤安装，无需先卸载。升级时请同时更新本机图片服务和 Creative Cloud 中的面板。

1.2.3 新增「任务 → 批量管理」，支持按批次或勾选暂停、继续、取消本地排队。如需立刻停止后续提交，先点「暂停新提交」。确认取消时已发出的生图请求会自动跳过，继续取图和保存。单独暂停的任务在重开面板或恢复队列后仍需手动继续。

## 下载安装包

在苹果菜单中打开「关于本机」，根据芯片或处理器选择一个完整的 ZIP。

| 电脑 | 下载 |
| --- | --- |
| Apple 芯片（M 系列） | [拾光生图 1.2.3 · Apple 芯片版](https://raw.githubusercontent.com/Namm-star/BeefTV-CanvasPro/shiguang-ps/mac/darwin-arm64/Shiguang-PS-1.2.3-darwin-arm64.zip) |
| Intel 处理器 | [拾光生图 1.2.3 · Intel 版](https://raw.githubusercontent.com/Namm-star/BeefTV-CanvasPro/shiguang-ps/mac/darwin-x64/Shiguang-PS-1.2.3-darwin-x64.zip) |

[下载文件 SHA-256 校验值](./SHA256SUMS.txt)

需要 macOS 13.5 或更高版本、已激活的 Photoshop 25.0 或更高版本，以及 Adobe Creative Cloud 桌面应用。系统还须满足所用 Photoshop 版本的要求。安装包未完成 Apple 开发者签名和公证，macOS 可能阻止运行。遇到拦截请保留提示截图，勿关闭系统安全保护。

## 安装与检查

1. 等现有生图任务结束，保存工作并退出 Photoshop。完整解压下载的 ZIP，保留同目录的所有文件。
2. 双击「安装或修复.command」，阅读提示后按回车。工具会为当前用户安装图片服务，并设为登录时启动。服务只监听本机 127.0.0.1 的 43861 端口。
3. 在 Creative Cloud 中确认安装「拾光生图 · UXP」。如果没有自动弹出，双击解压目录中的 `Shiguang-UXP.ccx`。
4. 打开 Photoshop，在「插件」菜单打开「拾光生图 · UXP」。保持面板打开，双击「检查安装.command」核对连接。此检查不扣积分。
5. 在面板设置中填写自己的 CanvasPro API Key。密钥由本机钥匙串保护，不会从 Windows 导入。Mac 和 Windows 版共用同一份签名模型配置。

## 建议先测两组

- 打开一份测试文档，选中两个商品图层，从取图下拉菜单选择「逐层提取」。确认出现两张缩略图、两组任务。
- 输入共用提示词，切换图层、缩放面板后继续输入。确认文字没有丢失。
- 开启「图层任务自动回填」，点击「试做首组」。确认成图已保存并回填到独立图层组，再提交剩余任务。**实际提交会消耗你的 CanvasPro 积分。** 若状态不明，先从任务页获取结果，避免重复提交。
- 如遇异常，请反馈芯片型号、macOS 版本、PS 完整版本、出错步骤和提示截图。请遮盖密钥、个人信息和客户素材。

## 修复和卸载

修复时重新运行「安装或修复.command」。卸载前如需清除 API Key，先在设置中移除。退出 Photoshop 后，在 Creative Cloud 的「管理插件」中卸载面板，再运行「卸载本机服务.command」。历史任务和成图会保留。
