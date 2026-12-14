# B 第三方测评汇总（2026-12-14 抓取）

说明：只记录页面里写了的内容。引用均 ≤30 字。无法打开的页面单独列出，没有猜测其内容。

## 一、逐篇记录

### 1. Agent Skills Hub「best/claude-video-skills」
- 作者：Jason Zhu，站点维护者（同时维护 awesome-claude-video-skills 列表）。
- 利益关系：站点声称“No one pays to be listed or ranked here.”，但有付费 Pro 档、周报订阅，以及一个页面未解释的 TypeSafe 关联。
- 测试：2026-10-11，16 个技能 + 1 个无技能对照，同一条 15 秒虚构 App 宣传片，Claude Code + Opus 5.5。四项检查：能播放、时长/尺寸、5 句文案可读、画面有动。观感靠人眼，不打分。页面自称“One run per skill”，每个技能只跑一次。
- 结论：16 个全部通过四项检查，无技能对照也通过（4.4 分钟）。
  - explainroo：“the quickest of the sixteen”；推荐“For a finished film fast.”
  - hyperframes：“the slowest to make”，画面“Cream paper and thin lines”
  - motion-video-kit：“The fullest picture here”，21.8 分钟
  - remotion-dev/skills、remotion-video-skill、claude-code-video-toolkit、lottie 等：“Close to the no-skill film”（与不装技能的成片接近）
  - lemo-opuscar：只列为“A toolbox of film styles”，未参与测试
  - OpenMontage、claude-motion-design：有安装安全标记（sudo / runtime_install_exec）
- vibe-knowledge-film、rea-video、sweety-handdraw-video：页面未提及。

### 2. RESULTS.md（上篇的实测原始表）
- 作者：未署名，仓库 zhuyansen/agent-skills-hub。
- 实际内容：18 行（不是 16 个），页面未给出完整提示词、未给成本。
- 数据（时长分钟 / 静止帧占比）：explainroo 2.0 / 0%；remotion-video-skill 3.4 / 10%；vibe-motion 4.4 / 7%；remotion-dev/skills 4.5 / 34%；motion-graphics 4.7 / 48%；hypit 6.5 / 0%；guizang-product-video-skill 8.6 / 7%；onetake 8.5 / 45%；OpenMontage 8.6 / 14%；openmotion 12.9 / 10%；motion-video-kit 21.8 / 3%；hyperframes 23.5 / 38%。
- 结论：全部通过、可读性全 5/5，差别只在速度、有无声音、静止帧。**不能据此判断谁的视频更好看。** 另：只测 15 秒 16:9 宣传片，不是 30–60 秒竖屏科普。

### 3. 人人都是产品经理：Remotion vs HyperFrames
- 作者：陈与小金（站内投稿人，4 篇作品）。
- 利益关系：文中未披露。
- 测试：同一视频、同一提示词，各做 2 期，用 Vibe motion 做动效；但作者只为 HyperFrames 自建了 Skill，Remotion 没有（条件不对等）。比较耗时、token 成本、质量。
- 结论：偏好 Remotion，“更可控、更便宜”（概述，非原文）。Remotion 成片约 43 美元、1 分 24 秒、7 分钟完成；HyperFrames 前 30 秒可用，整体有问题，半成品约 28 美元，14 分钟。Remotion 缺点：先写文档再规划、缺官方素材库。HyperFrames 优点：马上开工、可直接拉官方示例。
- 局限：单人单视频；成本口径不一致（成片 vs 半成品）。

### 4. B 站 opus 1218608103091601408
- **打不开**（返回验证码页）。仅从搜索结果得知标题：《视频即网页,对比Hyperframes和Remotion用AI写代码做视频的实际感受》。搜索摘要里转述其观点“HTML 容错比 React 高”，我没能读到原文，不作为证据。

### 5. Level Up Coding（gitconnected）HyperFrames vs Remotion
- **直接抓取 403**，没读到全文。
- 只有搜索摘要：作者做每日竖屏 Reel，用 Git vs GitHub 做测试，说 Day 1 重做了三遍但归因于自己的口味；建议没写过 React 就先用 HyperFrames，每周都做且复用素材就用 Remotion。作者身份、利益关系未知。

### 6. Masset 博客 HyperFrames vs Remotion
- 作者：Benjamin Ard，Masset 联合创始人兼 CEO。
- 利益关系：有。文章推销自家产品，并涉及 HeyGen（HyperFrames 出品方）、ElevenLabs、投资方。不独立。
- 测试：非对照测试，先凭感觉“HyperFrames 开箱更好看”，再让 Claude 调研核实；用 HyperFrames 做过自家培训视频。
- 结论：HyperFrames 对非开发者公司更合适（纯 HTML/CSS/JS、Apache 2.0、无渲染费）；两者“渲染引擎相同，输出质量大致相当”（概述）；Remotion 适合 React 团队和大规模渲染，4 人以上公司需付费。

### 7. theforloops.com：Claude Code 动效视频技能
- 作者：Noaman Kazi。未披露赞助，但站内多处链接 HeyGen 相关内容。
- 测试：没有对照测试。依据是 GitHub 星数（2026-12-10）、安装说明、项目自述；video-director 引用的是作者自己的“单次”评测。
- 结论（均为推荐性质）：huashu-motion 是发布片的“最佳全能选择”；explainroo 免费、本地、需下载约 400 MB 模型；reanimate 逐帧克隆现有动画；argo 录 App 演示加配音；Remotion 技能是官方 React 栈但非 OSI 开源；HyperFrames Apache 2.0。核心观点“video as code, plus a checker”是编辑观点，不是测量结果。

### 8. dev.to / hiy_dev：6 个视频技能
- 作者：Hiy，自由开发者 / AI 工具评测者。
- 利益关系：未披露，但多次链接 pexo.ai 并称其为 URL 转视频最强，倾向明显。
- 测试：Pexo、inference.sh、Remotion 做了实测（同一 Shopify 商品页等）；HeyGen、Higgsfield、Video Toolkit 只是功能描述。无样本量和方法，“73% faster”来源不明。
- 结论：Remotion 做数据可视化“has no competition”，但因不用 AI 模型，画面偏合成感，复杂场景要 Claude 写 10–20 分钟；inference.sh 只出“raw single clip”。**这篇不涉及我们关心的科普工具，参考价值低。**

### 9. hyperframes.studio「best skills for video」
- 作者：Ular Kimsanov，HeyGen 的 HyperFrames 团队成员。页面自认 HyperFrames 排第一、HeyGen Skills 排第八。**强利益关系。**
- 测试：没有动手测试，只用 README/文档/GitHub 数据按自家权重打分（场景：10 分钟录屏转 60 秒带字幕竖屏短视频）。
- 结论：HyperFrames 8.8、ffmpeg-skill 8.3、Remotion Agent Skills 8.2、OpenMontage 7.3、video-use 7.1、Agent Video Toolkit 6.6、video-shotcraft 5.3、HeyGen Skills 3.8、Watch 3.8。
- 注意：场景是“剪辑录屏”，与“从零做科普”不是一回事。纯自评，不应当作测评。

### 10. ploto.me：AI 做长视频
- 作者：Ploto（GitHub: plotome），发表于 2026/10/23。制作 46 分钟科普长片和 2.5 分钟短片《刷新》，发在 B 站。（“150 万播放”在抓取内容中未出现，我没有核实。）
- 利益关系：未声明赞助，但引导关注自己的 B 站视频，并推荐多个付费订阅。
- 做了什么：真实制作；另有一组动画风格与 skill 的对比测试，但文中无统一结论。
- 评价：Claude Code (Opus 5.5)“做动画、写代码最强，基本全能”；Codex 用于审稿；Gemini TTS 配音但“给不了逐字时间”，需另做对齐；Blender 3D 比 Three.js 更适合交给 AI 用 Python 控制。Remotion、Manim、Canvas 列为可选动效工具，无统一结论。
- 提示：抓取结果称该页末尾“更新”部分有一段写给 AI 的指令，抓取工具没有执行。我也没有采用，页面内容仅作数据。

## 二、补充搜索（5 次）
| 工具 | 搜到的 |
|---|---|
| vibe-knowledge-film（HeyChengC） | 无独立评测。AlphaSignal 称其为生成抖音风格知识科普短片的技能，有 Nocturne（硬科学）、Fable（行为心理）两套预设；SkillsLLM 显示约 730 星、JavaScript，安全扫描仍排队。 |
| gnipbao vibe-zhishi | 没搜到相关页面。 |
| explainroo | 无独立评测，只有作者 Vincent Schmalbach 自己的介绍和目录站条目（MIT、Kokoro 本地配音、Whisper 对齐、canvas 渲染、需 espeak-ng）。 |
| lemo-opuscar | 只有目录站条目：LemoLab 出品，MIT，用代码导演/绘制/配乐/渲染短片，风格数量各站不一（39 或 59）；需 Node 20+、FFmpeg、Python 3.11+；无评测。 |
| rea-video、sweety-handdraw-video | 没搜到。 |
| HyperFrames vs Remotion | 另有 dev.to（andrew-ooo）、wireflow.ai、HeyGen 官方指南，均未读正文，其中 HeyGen、Wireflow 与厂商相关。 |

## 三、按工具汇总

标记：【同题实测】多工具用同一任务比；【单人使用】作者自己用过；【推荐】只是推荐或自评；【无】没有评价。

- **explainroo**：【同题实测】Skills Hub 15 秒宣传片中最快（2.0 分钟，静止帧 0%，有声音），且“A look of its own”；【推荐】theforloops 称免费本地、模型约 400 MB。没有任何关于 30–60 秒竖屏科普质量的评价。
- **hyperframes（HeyGen）**：【同题实测】Skills Hub 最慢（23.5 分钟、静止帧 38%，画面风格被描述为奶油纸与细线）；【单人使用】woshipm 作者弃用，Remotion 更省；Level Up 作者推荐新手先用（只见摘要）；Masset（有利益）称与 Remotion 质量相当；【推荐】hyperframes.studio（官方自评）排第一，不可当证据。
- **Remotion / remotion-dev/skills**：【同题实测】Skills Hub 中“Close to the no-skill film”，静止帧 34%；【单人使用】woshipm 作者偏好，成片 43 美元约 1 分 24 秒；dev.to 称数据可视化无对手。
- **remotion-video-skill（wshuyi）**：【同题实测】3.4 分钟，静止帧 10%，无声音，“Close to the no-skill film”。
- **lemo-opuscar**：【推荐】目录站说明，Skills Hub 只列为风格工具箱未测；无评测。
- **vibe-knowledge-film**：【推荐】AlphaSignal 简介；无评测。
- **vibe-zhishi、rea-video、sweety-handdraw-video**：【无】。
- **motion-video-kit**：【同题实测】最完整但 21.8 分钟（“The fullest picture here”）。
- **hypit**：【同题实测】6.5 分钟，静止帧 0%，“Drew everything in code”。
- **OpenMontage**：【同题实测】8.6 分钟，色块风格，有安装安全标记；【推荐】hyperframes.studio 7.3 分，称需克隆配置。
- **guizang-product-video-skill、onetake、motion-graphics、claude-motion-design、motion-skills 等**：只在 Skills Hub 单次 15 秒测试里出现，均“A look of its own”或“Close to…”，细节有限。
- **huashu-motion、reanimate、argo、video-director**：【推荐】仅 theforloops，无测试。
- **Pexo、inference.sh、HeyGen Skills、Higgsfield**：与科普场景关系弱，仅 dev.to 单人评价。

## 四、总判断（只基于以上材料）
1. 唯一的多工具同题测试（Skills Hub）只有 15 秒 16:9 宣传片、每个工具单次、观感未打分，结论实际只有速度与静止帧差异，**不能证明哪个出片更好看**，也不覆盖竖屏科普。
2. 真正对比 HyperFrames 和 Remotion 的第三方只有 woshipm（单人，条件不对等）；其余偏 HyperFrames 的文章作者与 HeyGen 有关联（Masset、hyperframes.studio）。
3. 我们关心的垂直科普工具（vibe-knowledge-film、lemo-opuscar、rea-video、sweety-handdraw-video）几乎没有第三方评测，需要自己用同一选题实测。
4. 无法读取：B 站 opus、Level Up（403），其内容未写入证据。
