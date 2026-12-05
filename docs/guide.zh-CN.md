[English](guide.md) | [简体中文](guide.zh-CN.md) · [首页](../README.zh-CN.md)

# 安装与实际使用

## 1. 选择项目，复制 Skill

使用自己可控制的项目目录。下载并解压仓库，将其中整个 `skills/reference-to-website` 复制到目标项目的 `.agents/skills/`，结构为：

```text
my-project/
  .agents/skills/reference-to-website/
    SKILL.md
    references/
    scripts/experiment.py
```

macOS/Linux：在下载的仓库中运行，目标目录自行替换：

```sh
mkdir -p ../my-project/.agents/skills
cp -R skills/reference-to-website ../my-project/.agents/skills/
```

Windows PowerShell 对应命令：

```powershell
New-Item -ItemType Directory -Force ..\my-project\.agents\skills
Copy-Item -Recurse .\skills\reference-to-website ..\my-project\.agents\skills\
```

已有同名安装时先检查、备份，不要直接覆盖。当前 Codex 文档也列出用户级 `$HOME/.agents/skills`；项目级更容易审查和移除。打开目标项目；Codex 会检测技能变化，未显示时重启。先检查技能选择器，再显式调用。CLI/IDE 用 `$reference-to-website` 或 `/skills`；有技能选择器的 ChatGPT 客户端用 `@`。独立 Skill 的支持取决于客户端：本仓库是文件夹形式的本地技能，不是一键安装的插件商店条目。

安装位置和调用方式依据 [官方 Build skills 文档](https://learn.chatgpt.com/docs/build-skills)，核对日期 2026-10-08。Windows 指令未在 Windows 实机执行。

## 2. 准备有效描述

最低需要：可访问且有权使用的参考、网站用途、受众、必要内容/动作、交付边界。自然语言即可，不必写 JSON。

这些补充信息可避免代价较高的猜测：
- 参考中的构图、材质/光线、字体、运动、节奏，究竟哪一部分重要？什么不能照搬？
- 已有项目/框架、素材、字体和文案；占位内容要标明。
- 目标屏幕及主要流程：访客实际上要能做什么？
- 硬约束、已接受的保留项、动效/可访问性需求、时间和预算。
- 是否只要本地预览；如需公开发布，明确目的地和授权范围。
- 视频提供完整文件或可访问链接、关键时间点、声音是否重要，以及它是网站操作、影视剪辑还是设计过程。

凭证和私密素材不要放进仓库。有权查看参考不等于有权再分发。未经相应授权，不应把机密资料交给第三方媒体生成服务。

## 3. 要求可运行产物

可用[示例输入](../examples/inputs/README.zh-CN.md)。应得到简短参考契约、可运行文件、真实浏览器检查与清楚的限制。只读源码或漂亮效果图不等于完成网站。环境不能检查视频/浏览器时，应说明缺口，不能虚构检查。

小型新静态网站可以采用原生 HTML/CSS/JavaScript，但不是强制规则；已有项目应遵循原框架。没有生成媒体工具时，可使用获授权的现有素材或明确标注的占位内容。Skill 不应擅自购买服务或安装依赖。

## 4. 审阅与迭代

一次指出一个关系，例如：“保留布局和文字，只让空状态和有内容状态的边缘高光更柔和。”说明这是否仅适用于本项目。真正卡在审美选择时，对比两个控制变量的候选，不要用虚构美感分数。普通功能故障由代理排查修复，不应把日常 QA 交给用户。

有效审查记录包括问题、实际证据、已标注假设、有范围的决定和真实结果。这是可见设计记录，不是私有思维过程。[案例摘要](cases.zh-CN.md)提供了真实修复实例。当重要约定检查有证据，且下一步需要人类偏好、缺失工具或新授权时，可以结束本轮。

## 5. 本地运行两个网站

在仓库根目录：

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory examples/nocturne
# 也可替换为 examples/interval；同时运行时另一个用 8001。
```

打开 `http://127.0.0.1:8000`。仅绑定本机，Ctrl+C 停止；Windows 使用 `py -3`。无需安装包或构建。NOCTURNE 的 Google Fonts 在离线或网络受限时可能改变字体表现。演示数据虚构、不持久化，也不向后端提交。

## 6. 可选记录工具

Python 3.9+ 标准库即可，在仓库根目录：

```sh
python3 skills/reference-to-website/scripts/experiment.py init local-run
python3 skills/reference-to-website/scripts/experiment.py capture local-run --kind review --file my-review.txt --note "实际审查；无秘密信息"
python3 skills/reference-to-website/scripts/experiment.py validate local-run
python3 skills/reference-to-website/scripts/experiment.py freeze skills/reference-to-website local-snapshot
python3 skills/reference-to-website/scripts/experiment.py verify local-snapshot
```

先创建 `my-review.txt` 再捕获；同一时刻只运行一个写入者。外发前保存实际完整提示，之后保留实际回执与结果，不能重构丢失历史冒充原件。哈希检查只检测字节变化，不证明真实、派发、完整性、权限或人类认可。冻结拒绝嵌套/已存在目的地及符号链接。记录目录保持私密，不放入公开内容。

## 7. 故障排查与移除

- 找不到 Skill：确认整个目录与 `SKILL.md` 位于 `.agents/skills`，打开正确项目，必要时重启，并检查重名。
- 参考打不开：附有权使用的本地文件或选定图片；未采样的动作/声音标为未知。
- 缺浏览器/媒体工具：采用获准替代方案，说明仍未验证的状态；Skill 本身不会赋予工具。
- 端口占用：改用 8001。缺 Python：用已具备的静态服务器，或先获准再安装 Python。
- 中文乱码：保持 UTF-8；本包 v0.1 工具显式使用 UTF-8 读写。
- 移除：保存本地修改后，仅删除复制进去的技能文件夹；网站文件独立存在。
