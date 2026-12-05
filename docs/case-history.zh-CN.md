[English](case-history.md) | [简体中文](case-history.zh-CN.md) · [首页](../README.zh-CN.md) · [案例](cases.zh-CN.md)

# 实际测试 Prompt 与修复记录

本页汇报测试 NOCTURNE 与 INTERVAL 时实际使用的执行提示、图像生成提示、可见设计问答记录和修复指令。不是汇报用户写了什么，也不把后来教学示例冒充历史 Prompt。

当时网站由执行任务驱动，随后直接编辑 HTML/CSS/JavaScript；**没有另一个外部建站器的生成 Prompt**。图像生成则有 5 份完整保留的实际 Prompt，原文如下。执行任务仅公开安全节选；不公开私密路径、协调信息或内部操作指令。

范围：2026 年 10 月 8 日留存实验，NOCTURNE v4 与 INTERVAL 作品 v0。原始执行请求及修复记录仍保存在私密实验包，本页不假装是完整执行转录。

## 实际网站执行 Prompt

助手根据用户任务与冻结方法整理了执行请求。下方是其中共用目标段的原文。**它是执行请求的节选，不是用户逐字提示，也不是执行请求全文。** 此公开呈现省略环境路径、协调与操作指令。

> User goal: a polished interactive showcase website inspired by the supplied video and brief, not a video player or generic portfolio template. Infer a coherent fictional subject and generated content; no personal works, name, contacts, or identifiable projects of the user. Label fictional content discreetly and honestly. Translate visual/motion principles with original or legitimately reusable assets, not copied Arknights logos/characters/video frames.

中文摘要：根据视频与简述制作精致的交互展示网站；自行推导连贯的虚构主题、生成内容并明确标注；不使用用户作品与身份信息，以原创或合法可复用的素材转译视觉和运动原则，不复制参考中的角色、标识与帧图。

每例实际输入是下方参考表中的上传片段与风格提示。网站直接编辑源码，没有另发给外部建站器的实现提示。素材生成请求与网站执行请求分别记录。[可复制输入示例](../examples/inputs/README.zh-CN.md)是后来新写的教学材料，**不是历史最初提示**。

## 实际图像生成 Prompt

以下五段按原始记录逐字保留，未翻译、未改写；标题为导航标签。NOCTURNE 两次请求、INTERVAL 三次请求，无重试／重生成。它们是素材生成提示，不是整个网页的生成提示。

### NOCTURNE — instrument / 仪器

> Use case: product-mockup
> Asset type: square 1:1 in-page hero image, intended on an ivory background with technical annotations overlaid later in HTML.
> Primary request: An isolated original fictional orbital magnetic-memory instrument, camera front three-quarter view. A large circular annular recording device with black anodized metal casing, finely machined concentric rings, an inset pale luminous olive glass center, tangible dark brushed metal, restrained acid yellow calibration marking, a few chrome edges and exposed mechanical details.
> Scene/backdrop: Genuine transparent background.
> Composition/framing: Square 1:1 canvas. Object occupies 80% of canvas.
> Style/medium: High-end physical prop photography, contemplative retro-science cassette futurism.
> Lighting/mood: Strong soft studio lighting from upper left.
> Constraints: No text, no logos, no copied characters, no human.

### NOCTURNE — orbital scene / 轨道场景

> Use case: stylized-concept
> Asset type: wide 16:9 landscape background behind an interactive signal archive, dark visual panel.
> Primary request: Fictional orbital transmission observation: an enormous dark planet half in shadow, pale desaturated jade atmospheric light along its upper-left edge, deep near-black space and a very thin luminous diagonal orbital trail.
> Composition/framing: Wide 16:9 landscape. Object on right half, generous dark negative space at left.
> Materials/textures: Subtle photographic film texture.
> Lighting/mood: Mysterious restrained cinematic analog science mood.
> Constraints: No typography, logos, UI, characters, or recognizable copied assets.

### INTERVAL — main-specimen

> Use case: stylized-concept
> Asset type: original specimen image for the fictional experimental form archive INTERVAL
> Primary request: One astonishing deconstructed folded white porcelain torus, ribbonlike layered planes breaking apart in an orderly exploded arrangement around a hollow circular center.
> Materials/textures: Matte chalk porcelain, silver-gray edges, very detailed fine material texture. Sculptural impossible but physically rendered form.
> Scene/backdrop: Isolated on pure black with solid black corners.
> Composition/framing: 1024x1024 square image. Whole object visible, filling about 75% of the square frame. Almost symmetrical with some purposeful asymmetry.
> Style/medium: Museum specimen photograph.
> Lighting/mood: Dramatic narrow white directional studio lighting; faint pale blue edge tint only.
> Constraints: Exactly one original specimen. No logos, text, people, characters, weapons, UI, or watermark.

### INTERVAL — architectural-specimen

> Use case: stylized-concept
> Asset type: original specimen image for the fictional experimental form archive INTERVAL
> Primary request: A tall impossible column made of floating white limestone fins, each rotated and displaced around a central void.
> Materials/textures: Fine fine stone texture with cool highlights; limestone material study.
> Scene/backdrop: Isolated on pure black with solid black corners.
> Composition/framing: 1024x1024 square frame; whole form visible.
> Style/medium: Dimensional sculptural studio material study, not a building rendering or scene.
> Lighting/mood: Strong dimensional studio lighting.
> Constraints: Exactly one original specimen. No logos, text, people, characters, weapons, UI, or watermark.

### INTERVAL — metallic-specimen

> Use case: stylized-concept
> Asset type: original specimen image for the fictional experimental form archive INTERVAL
> Primary request: A highly polished silver sphere burst into exactly 12 large curved fragments, frozen in an exploded arrangement around its missing core.
> Materials/textures: Highly polished silver with a few small cobalt ceramic inlays.
> Scene/backdrop: Isolated on pure black with solid black corners.
> Composition/framing: 1024x1024 square frame; whole object visible and fills about 75% of the frame.
> Style/medium: Uncanny sculptural studio material study.
> Lighting/mood: Crisp directional reflections.
> Constraints: Exactly one original specimen in exactly 12 large curved fragments. No logos, text, lettering, people, characters, weapons, UI, or watermark.

## 实际可见设计问答原文

以下是当时写下的简洁设计评审工件，保留问题、观察／假设与决定原文；不是补写的对话，也不是隐藏推理。两例各有一批，分别五项和四项；这些记录没有被另发给一个外部建站器。INTERVAL 的 E01–E05 是该记录对片段中的黑白场、孤立形态、关节化运动、构造线和尺度切换的证据标号。后文另有中文摘要。

### NOCTURNE

> - Q: Which reference relationships survive a useful website? Observed: full-video contact sheet at 5-second intervals shows black/ivory alternation, acid-yellow calibration marks, oversized/small typography contrast and long horizontal compositions. At 59–66 seconds, a photographed interior gives way to a diagram with diagonal route, numbered altitude rulers, then an isolated metallic orbital sculpture. Decision: make a fictional orbital listening archive, with an ivory editorial surface, precision black apparatus, calibrated yellow route marks. Assumption: subject is invented and reversible; no claim of user preference beyond cassette futurism.
> - Q: Is movement continuous camera travel or UI? Observed: 28–34-second sequence (2 fps) moves across luminous mechanical hardware, cuts to an amber horizontal band, then logo overlay. 59–66 seconds cuts through distinct visual modes. Decision: do not mimic cuts as a mandatory intro. Translate into deliberate user-selected transmissions, brief panel wipes, an orbit animation with pause, and a user-driven cutaway. No audio; reference audio not heard.
> - Q: What owns the focal hierarchy? Observed: 41-second full-resolution frame has luminous olive-ivory light on deep black mechanical geometry, soft bloom, and small text at left. Decision: original vector mechanical listening instrument is focal, with editorial scale in adjacent title; a restrained ivory/black/yellow palette and reflective ring gradients. No source frames, characters, or logos in output.
> - Q: What will visitors actually do? Hypothesis: exploring fictional recorded signals fits the reference's technical-exhibition tone. Decision: choose three transmissions, inspect a full record in accessible dialog, manipulate instrument cutaway, and navigate the archive. Generated records labeled fictional. No submission, account, or implied real telemetry.
> - Q: What is preserved on phones or reduced motion? Decision: stack composition, preserve selected record and controls, collapse secondary decorative labels, allow standard document scrolling. Respect reduced motion and provide explicit motion pause. Keyboard-native controls and dialog Escape/return focus.

### INTERVAL

> 1. Question: What survives the film-to-website translation? Evidence E01–05. Assumption: the relation of object, diagram and negative space matters more than specific birds/weapons/characters. Decision: fictional INTERVAL form archive, three generated sculpture specimens with active deconstruction and diagram views. Outcome pending.
> 2. Question: How can motion be useful rather than a forced film intro? E02–03. Assumption: user-controlled separation translates articulation while keeping navigation immediate. Decision: visible range input, assemble/deconstruct toggle, persistent specimen selection and note drawer. Short state transitions; no forced intro or audio. Outcome pending.
> 3. Question: How to represent black-to-white phase shift without arbitrary theme switching? E04. Assumption: dark specimen lab followed by pale reading/cross-section section carries analytic sequence. Decision: black interactive first section, white editorial anatomy section with detached serif typography. Outcome pending.
> 4. Question: How to keep deconstruction usable on phone? E01 and accessibility constraint. Assumption: preserve focal form and restrained leaders, collapse side information below specimen instead of shrinking text. Decision: mobile single column, clear buttons, reduced-motion mode, native range keyboard input, visible focus and native dialog. Outcome pending.

## 实际修复指令节选

下面逐字节选当时的直接编辑行动／可见修复记录，仅选与修改相关的句子，其余内容省略。它们不是另一个外部建站器收到的 Prompt；实际执行为源码编辑。版本关系见标题，完整预检和修复时间线在后文。INTERVAL 记录是可见修复决定，执行另有编辑脚本，没有独立的自然语言建站器修复 Prompt。

### NOCTURNE v0 → v1

> Evidence: screenshots-v0/desktop-assembly.jpg and rendered DOM geometry show three layers each 220px high but 125px apart at 100%. Top layer obscures the next layer's index/title.
> Question: Can each layer's complete label be read at maximum separation?
> Decision: Limit the diagram layer height to 170px, place shared origin at 190px, and separate outer layers by 180px at 100%, keeping the 560px diagram region. Reduce diagram padding/title margins and omit decorative bottom lines. Preserve all records, artwork, palettes, layout outside assembly, and interactions. Native keyboard range remains unchanged.

### NOCTURNE v1 → v2

> Actual direct edit removes arrows from explore/open/next/return controls and tab indicators. Meaningful text remains. No content, image, layout, or interaction changes.

### NOCTURNE v2 → v3

> Observed: layer cards are individually readable with 10px separation, but the assembly caption's top at 570.05 intersects the bottom of the last card at 587.05 (17px overlap). Screenshot screenshots-v2/narrow-assembly.jpg and DOM geometry confirm.
> Decision: increase assembly min-height from 560 desktop / 555 mobile to 610px everywhere. Do not change layer geometry or other sections. Expected: caption at least 38px below core at maximum separation. Recheck at narrow and desktop; preserve v2 source first.

### NOCTURNE v3 → v4

> Remove this redundant decorative annotation; retain instrument identification at top-left and specification at lower-right. This avoids altering functional content or the hero dimensions.

### INTERVAL candidate → artifact v0 / 初始候选 → 作品 v0

> Question: Does the specimen preserve negative space and avoid obscuring controls? Observed preflight-desktop.png at 1180×757: oversized raster group extends beyond stage and black bitmap corners cover top metadata and bottom border. Mobile narrow window confirms extension into specimen information at 100% separation. Decision: contain stage overflow, reserve 8–12% stage inset, blend image group with explicit dark stage background; other hierarchy/content untouched.

## 输入与视频出处

| 案例 | 历史实际输入 | 用户风格提示 | 事后补充的参考链接 |
|---|---|---|---|
| NOCTURNE / test_1 | 上传的 test_1.mp4；100.12 秒；1920×1080；25 fps | 磁带未来主义 | [Bilibili 参考视频](https://www.bilibili.com/video/BV1DM411V72x/) |
| INTERVAL / test_2 | 上传的 test_2.mp4；57.6 秒；1280×720；25 fps | 解构主义 | [Bilibili 参考视频](https://www.bilibili.com/video/BV15HLdz6E99/) |

链接与案例的对应关系由用户在实验后补充，链接不是当时记录的实验输入。远端标题、完整内容，以及与上传片段的逐字节／逐帧一致性均未核实。历史记录中的采样时间相对于本地上传片段，不能当作已核实的线上完整视频时间位置。受保护的视频文件和抽帧不在公开包中再分发。

## 实现前的可见问题

下表问题为留存可见评审工件的原英文及中文翻译；回答为当时证据与决定的简明摘要，不是隐藏推理的对话记录。每例所有问题同处一个实现前批次。此时的可访问性要求是计划，实际测试覆盖及缺口见[案例说明](cases.zh-CN.md)。

### NOCTURNE

| 原始可见问题及翻译 | 已记录回答与决定摘要 |
|---|---|
| Which reference relationships survive a useful website? / 哪些参考关系适合转成可用网站？ | 黑白交替、校准标记与字号尺度差异，引出虚构轨道声音档案。主题属于明确假设，不代表用户偏好已经确认。 |
| Is movement continuous camera travel or UI? / 运动是连续镜头移动，还是界面操作？ | 镜头剪辑转为用户选择信号、短转场、可暂停轨道和受控分层，不做强制片头或音频。 |
| What owns the focal hierarchy? / 谁承担视觉焦点？ | 深色机械几何与发光中心作为仪器主体，搭配大标题；最初的具象矢量计划在 v0 前被调整，见时间线。 |
| What will visitors actually do? / 访客实际能做什么？ | 切换三条虚构信号、查看记录弹窗、操作分层图并导航档案。 |
| What is preserved on phones or reduced motion? / 手机和减少动态时保留什么？ | 纵向排布并保留内容与控件，简化装饰标注，计划提供暂停、减少动态、键盘与弹窗支持。 |

### INTERVAL

| 原始可见问题及翻译 | 已记录回答与决定摘要 |
|---|---|
| What survives the film-to-website translation? / 从影片转成网站时保留什么？ | 保留物件、分析图与留白关系，建立包含三件生成标本的虚构形态档案。 |
| How can motion be useful rather than a forced film intro? / 运动怎样服务操作，而不是成为强制片头？ | 用分离滑杆、聚合／解构开关、持续标本选择与笔记配合短转场。 |
| How to represent black-to-white phase shift without arbitrary theme switching? / 如何表达黑到白的阶段变化，而非任意切换主题？ | 暗色标本实验区之后接浅色解剖阅读区，采用分离的衬线字排版。 |
| How to keep deconstruction usable on phone? / 如何让解构在手机上保持可用？ | 单列主体、信息移到物件下方，保留可用按钮、原生键盘滑杆、可见焦点与弹窗。 |

## 轮次的计数口径

| 留痕单位 | NOCTURNE | INTERVAL |
|---|---:|---:|
| 实现前可见评审批次 | 1 | 1 |
| 该批的问题条目 | 5 | 4 |
| 首次留存部署后的代码修正 | 4 | 1 |
| 其中由制作方浏览器自检驱动的视觉修复 | 3 | 1 |
| 其中外部程序性规范清理 | 1 | 0 |
| 原创资产生成请求 | 2，无重试 | 3，无重新生成 |
| 留存的已部署候选 | 5：作品 v0–v4 | 2：托管第 1、2 版 |
| 最终作品标签 | v4 | v0＝托管第 2 版 |
| 方法冻结后新增的人类审美问答 | 0 | 0 |

一个问题、一个评审批次、一次素材请求、一次代码修复与一次部署是不同单位。下表中的预检改动也确实发生，不能忽略，更不能事后拆成虚构的问答轮次。截图张数不等于检查轮数。没有新增人类审美反馈，不等于没有外部程序性干预，也不代表人类已认可审美结果。

## 修复时间线

| 案例与阶段 | 证据、行动与边界 |
|---|---|
| NOCTURNE，v0 前 | 外部程序性纠正将原计划的具象 SVG/CSS 图像改为两张生成栅格图，保留功能几何示意。另有调大字号的可读性预检。这些 v0 前编辑没有独立编号轮次。 |
| NOCTURNE，首个完整 v0 | 完整源码与部署已留存，此时尚未获得浏览器证据。它是作品起始版本，不代表已经通过浏览器 QA。 |
| NOCTURNE，v0 → v1 | 自检发现 220 px 高卡片仅相隔 125 px，遮住标签；改为 170 px 高、180 px 偏移，留出 10 px 间隙。 |
| NOCTURNE，v1 → v2 | 外部程序性纠正移除控件装饰箭头；属于制作规范清理，不是新增参考或人类审美反馈。 |
| NOCTURNE，v2 → v3 | 窄屏自检发现末卡与说明重叠 17 px；舞台增高到 610 px，复测留出 38 px 间距。 |
| NOCTURNE，v3 → v4 | 桌面检查发现首屏冗余注释与底部标签冲突，删除该冗余注释。 |
| INTERVAL，首次部署前 | 生成图包含支撑脊柱，碎片数量也与提示不同；按实际像素调整文案，不重新生成。一次预检编辑批次还调大了控件与元信息字号。 |
| INTERVAL，初始候选／托管第 1 版 | 首次部署后发现栅格组越界，黑色角块遮住相邻元信息和边框；尚不是首个完整作品 v0。 |
| INTERVAL，制作方修复 01／托管第 2 版 | 限制舞台溢出、预留内边距并调整图片与背景混合；检查桌面、窄屏与放大视图。修复后候选才冻结为首个完整作品 v0。 |
| 两例，最终版本之后 | 独立浏览器复核与交付检查在所测范围内未发现重大阻塞问题，没有形成额外修复版本，建议未实施。这些是检查，不是额外的人类反馈或代码修复轮次。 |

方法 v0、网站作品 v0 与托管版本号是不同命名体系。尤其 INTERVAL 的 v0 不代表“零次修复”。本次文档更新不改动包内最终网站源码与素材。

## 证据边界

本公开说明核对了留存的执行请求、实现前可见评审、预检编辑、修复行动／diff、版本／部署记录和浏览器检查报告，不公开原始操作历史。执行目标与修复节选、完整图像 Prompt、可见评审原文，均与翻译或摘要明确区分。仅凭公开目录仍不能精确重放完整原实验，详见[证据与局限](evidence.zh-CN.md)。
