# 拾光生图 · Photoshop 插件 1.2.4

| 平台 | 下载安装包 |
| --- | --- |
| Windows x64 | [Windows 安装器](https://raw.githubusercontent.com/Namm-star/BeefTV-CanvasPro/shiguang-ps/Shiguang-PS-1.2.4-Setup.exe) |
| Mac · Apple 芯片（M 系列） | [Apple 芯片内测版](https://raw.githubusercontent.com/Namm-star/BeefTV-CanvasPro/shiguang-ps/mac/darwin-arm64/Shiguang-PS-1.2.4-darwin-arm64.zip) |
| Mac · Intel | [Intel 内测版](https://raw.githubusercontent.com/Namm-star/BeefTV-CanvasPro/shiguang-ps/mac/darwin-x64/Shiguang-PS-1.2.4-darwin-x64.zip) |

1.2.4 新增启动完整性校验。如果出现校验失败提示，请使用下方对应平台的完整安装包修复，避免混用不同版本的文件。

## 安装和在线升级

Windows 1.2.0 起和 Mac 1.2.2 起的用户可在「设置 → 拾光生图插件 → 检查插件更新」下载。安装前请等待在途任务结束，保存工作并退出 Photoshop。无需提前卸载旧版。

- **Windows** 运行安装器，根据提示选择安装或升级。重新打开 Photoshop，在「窗口 → 扩展功能（旧版）」打开「拾光生图」。更早版本请直接下载上方安装器。Windows 安装器未做 Authenticode 签名。
- **Mac** 完整解压 ZIP，运行「安装或修复.command」，在 Creative Cloud 中确认安装面板。此内测版尚未完成 Mac 真机验证、Apple 开发者签名和公证，系统可能阻止运行。请查看 [Mac 安装和检查步骤](./mac/README.md)。

## 管理本地排队

1. 若需要立即停止新提交，在「任务」页点击「暂停新提交」。已发出的任务会继续取图、保存和按原设置回填。
2. 点击「批量管理」，按批次筛选或勾选部分任务，选择暂停、继续或取消排队。单独暂停的任务在恢复队列或重启后仍需手动继续。
3. 确认取消时，插件会再次核对状态。已发出的生图请求即使还没收到任务号也无法撤回。若显示「核对中」，请等待原批次返回结果，避免重复提交。
