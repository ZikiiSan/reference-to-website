[English](README.md) | [简体中文](README.zh-CN.md)

# Reference to Website · 从参考到网站

## 最新：发布包 v3.1

参考图不足以确定重要美术方向时，先搜索 2–3 个有来源的图片方向，交给用户确认后再落定。等待期间可继续独立工作，但不会以沉默代替选择。[v3.1 使用说明](docs/upgrade-v3.1.zh-CN.md) · [测试记录](docs/validation-v3.1.md)。已冻结的 v3 试验保持不变。

## 发布包 v3：艺术原理、结构差异与项目内反馈

新增结构候选、分层混合风格分析，以及实际可运行的本地反馈记录与回滚。v3 是发布包版本，不是 Library 文件版本。[升级与迁移说明](docs/upgrade-v3.zh-CN.md) · [四站诊断](docs/audit-four-sites.md)。下列历史演示均早于 v3，不能当作新版有效性的证明。

最短开始：`$reference-to-website 用这个参考做网站。` 附上参考即可，不要求你先说出艺术流派。音乐分析是可选项，只有工具确实支持聆听时才报告。

一个实用的 Codex Skill：把参考图片、视频与简短设计描述，转成可运行的网站，并保留可追溯的设计决定和真实浏览器检查。

**参考 → 证据 → 设计契约 → 有范围的实现 → 浏览器反馈。**

这是固定参数模型的上下文驱动迭代，**不是模型训练或强化学习**，也不能保证一次猜中设计师的审美。

## 先看两个案例

### NOCTURNE · 虚构的轨道声音档案
[在线演示](https://nocturne-signal-archive.harryyangziki.chatgpt.site) · [可运行源码](examples/nocturne) · [案例说明](docs/cases.zh-CN.md#nocturne) · [参考视频（用户事后提供）](https://www.bilibili.com/video/BV1DM411V72x/)

![NOCTURNE 生成网站的桌面状态](assets/nocturne-desktop.jpg)

象牙白与黑色交替、酸黄色标记、生成的仪器图像，以及可切换的信号记录、笔记弹窗和装配控制。

### INTERVAL · 虚构的形态研究展览
[在线演示](https://interval-form-archive.harryyangziki.chatgpt.site) · [可运行源码](examples/interval) · [案例说明](docs/cases.zh-CN.md#interval) · [参考视频（用户事后提供）](https://www.bilibili.com/video/BV15HLdz6E99/)

![INTERVAL 生成网站的桌面状态](assets/interval-desktop.png)

冷灰物件、错位衬线字与钴蓝点缀，包含标本选择、注释开关和用户控制的栅格切片。它不是真实 3D 模型或物理模拟。

截图来自已记录的浏览器状态，不保证可变的在线地址永远与之相同。两站均使用虚构数据与生成图像。原参考视频及抽帧不在公开仓库中重新分发。

实际执行任务节选、五份图像生成 Prompt 原文、可见设计问答与修复指令见[实际执行 Prompt 与修复记录](docs/case-history.zh-CN.md)。实现前分别为 1 批／5 项与 1 批／4 项问题，不是 5 轮／4 轮；两例分别有 4 次与 1 次首次部署后的代码修正。视频链接为用户事后补充，远端完整内容与上传片段的一致性未核实。

## 快速开始

1. 下载仓库并检查文件；不会自动执行安装器。
2. 将整个 `skills/reference-to-website` 文件夹复制到项目的 `.agents/skills/` 中，不能只复制 `SKILL.md`。
3. 在 Codex 打开项目；CLI/IDE 用 `$reference-to-website` 调用。提供 `@` 技能选择器的客户端可在那里选择已安装技能。
4. 附上有权使用的参考，并说明用途、真实内容、必要交互、约束和发布权限。

首次使用的简短示例（新写输入，不是历史测试 Prompt；附上视频后发送）：

> 使用 $reference-to-website，参考这个视频的视觉风格和动态效果，做一个作品展示网站。内容用虚构数据，其余由你设计。

继续阅读：[安装与使用](docs/guide.zh-CN.md)、[可复制输入](examples/inputs/README.zh-CN.md)、[方法](docs/method.zh-CN.md)、[证据与局限](docs/evidence.zh-CN.md)。

## 仓库内容

- `skills/reference-to-website/`：通用 Skill、按需参考指南、证据记录/反馈版本/结构记录检查工具
- `docs/`：中英对应的实用指南、方法、证据及案例
- `examples/inputs/`：可修改的任务描述；为公开教学新写，并非历史实验原提示
- `examples/nocturne/`、`examples/interval/`：最终静态 HTML/CSS/JavaScript 和生成资产
- `assets/`：仅上述生成网站的截图
- `tests/`：本地 Python 测试，无需 GitHub Actions 或云凭证

## 依赖与费用

兼容 Skill 的代理需要项目文件访问和相应开发工具。视觉核查需要图像/视频读取与真实浏览器。Python 3.9+ 可用于记录、测试和本地预览；FFmpeg 可选，用于视频抽帧。生成媒体工具可选，取决于账户与环境。Skill 不会自动安装 API、插件、模型、浏览器或付费服务，但现有代理、媒体生成和托管的使用仍可能产生费用。

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory examples/nocturne
# 打开 http://127.0.0.1:8000；Ctrl+C 停止。
python3 -m unittest discover -s tests -v
```

Windows 可将 `python3` 换为 `py -3`；Windows 命令仅为操作指引，未在 Windows 实机测试。NOCTURNE 在线请求 Google Fonts，离线回退系统字体；INTERVAL 使用系统字体。两站均无后端或真实提交流程。

## 重要边界

两个无对照案例说明流程可执行，不证明优于普通提示。人类审美偏好仍未验证。已有检查是局部检查，不是可访问性认证或跨设备保证。私密参考、凭证、个人信息和项目日志不要放进公开仓库。默认本地/私密预览；某个项目的发布许可不会转移到其他项目。

**原创 Skill、代码和文档采用 MIT。** 生成媒体和第三方材料另有权利注意事项；复用或再分发前请阅读[权利与来源](RIGHTS.zh-CN.md)。这是独立工作流工具包，不是 OpenAI 官方产品。
