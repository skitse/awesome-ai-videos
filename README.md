# Awesome AI Videos · 用 AI 和代码做视频的开源仓库（评分版）

[中文](#中文) · [English](#english)

## 中文

这里收集的是**让 AI（Claude Code、Codex 等）用代码做出视频**的开源仓库：

- 知识讲解
- 复刻爆款
- MV
- 动效与风格
- 一键短视频
- 成片源码
- 底层框架

和别的合集不同的地方有三点。

**每个仓库都有评分和等级，并且看重「新一代」。**

Opus 5.5（2026-09-22 发布）前后，用 AI 写代码做视频是两个时代。所以评分最看重四件事：

- 什么时候做的
- 是否面向 Opus 5.5 级的模型
- 星数涨得多快
- B 站上相关视频的播放和收藏

然后才看样片、好不好装、能否商用。

头部的 49 个仓库，我们看了样片的抽帧（每条 12 帧），并读了 GitHub issue、B 站测评视频的评论和第三方测评文章，再加减分，标 👀。评分标准见 [docs/rubric.md](docs/rubric.md)，评价原始材料见 [data/reviews/](data/reviews/)。

**这份评分能说明什么、不能说明什么：**

能说明：
- 哪些仓库是新一代、给强模型用的
- 哪些涨得快、做出来的片子有人看
- 哪些仓库作者展示的样片好看
- 哪些仓库要付费、不支持竖屏或中文、不能商用
- 哪些仓库有用户报告过坑

不能说明：
- 拿同一个题目给它们，谁做得最好。我们没有逐个安装运行，抽帧也看不出节奏和声音。
- 垂直类工具，比如 Vibe 知识大赏系、手绘讲解类，几乎没有第三方测评。

**来源不只 GitHub。**

- 合并了 11 个同类合集。
- 从 758 条 B 站视频的简介里抽了 GitHub 链接。很多教程和爆款作品都把仓库放在简介里，这部分是别的合集没有的。
- 能对上的仓库，附上 B 站视频的播放量。

**标出实际会卡住你的地方。** 能不能放中文、能不能出竖屏、能不能商用、是不是必须付费。

数据截至 **2026-12-14**。星数和更新时间会过期，可以用 `scripts/` 里的脚本重跑。

### 先看这几条

- 想做**中文知识短片**：看「知识讲解」里的 Vibe 知识大赏系。
  - 这个格式已经跑通：画面全用代码画，字幕就是解说，卡在 BGM 拍点上。B 站上同名系列 5 条视频共 1714 万播放、44 万收藏。
  - 但这些爆款用的是哪个工具，没有公开。复刻这个格式的十几个技能，目前都还没有独立测评。
- 想**复刻一条你喜欢的爆款**：看「复刻爆款」。逐镜头拆解有免费工具。
- 想做**惊艳的 MV**：看「作品源码」。B 站播放过百万的代码 MV，有几条开源了全部源码。
- 不知道装什么：第三方实测里，不装任何技能的 Claude Code 也能做出合格的片。技能的价值在于带来风格、流程，或者让你能处理素材，并不决定片子能不能做出来。

### 列表

<!-- LIST:START -->
共收录 **431** 个仓库：S 级 7 个，A 级 59 个，B 级 164 个，C 级 201 个。下面每类列出 S、A、B 级；C 级和全部字段见 [`data/repos.csv`](data/repos.csv)。

**431** repos: 7 S, 59 A, 164 B, 201 C. Each section lists S, A and B; every repo and field is in `data/repos.csv`.

图例：🆕 Opus 5.5 发布（2026-09-22）后创建 · 🧠 README 写明面向 Opus 5.5 级模型 · 📱 支持竖屏 · 🀄 支持中文 · 💰 必须付费 · ⚠️ 不可商用 · 🧪 通过第三方实测 · 👀 看过样片抽帧，部分参考了用户评价


### 知识讲解 · Explainers

| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |
|:-:|--:|---|--:|---|--:|---|---|
| **S** | 83 | [andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge) [样片](https://github.com/andyhuo520/vibe-knowledge/releases/download/v1.0.0/style-flash-42s.mp4) | 1.2k | 2026-10 | [1760](https://www.bilibili.com/video/BV1Sj4468EZz) | 一个知识点做成有旁白、每句有出处的 1080p60 知识短片，44 套风格<br><sub>👀 中文知识短片多风格，信息密度高</sub> | 🆕🀄👀 |
| **A** | 81 | [vincentsch/explainroo](https://github.com/vincentsch/explainroo) [样片](https://github.com/user-attachments/assets/6dd5dc32-c975-4e0e-8cd4-2ef3ccc11e61) | 1.6k | 2026-09 |  | Agent 写稿与 scenes.js，本地 Kokoro 配音、逐词定时，渲出讲解视频<br><sub>👀 画面干净但偏简单；横评里出片最快</sub> | 🆕🧠📱🀄🧪👀 |
| **A** | 80 | [geeklee/srt-whiteboard-animation](https://github.com/geeklee/srt-whiteboard-animation) [样片](https://github.com/geeklee/srt-whiteboard-animation/blob/HEAD/examples/scene-01-monkey-mountain-stream.gif) | 6.2k | 2026-07 | [829](https://www.bilibili.com/video/BV1p14G65EKt) | 把 SRT 字幕做成暖米黄纸张底的流式笔迹白板手绘动画 MP4<br><sub>👀 中文白板手绘成熟；用户评价两极，有人说丝滑，有人说画得简陋</sub> | 🀄👀 |
| **A** | 78 | [HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film) [样片](https://github.com/HeyChengC/vibe-knowledge-film/blob/HEAD/examples/fold_C.gif) | 2.0k | 2026-10 |  | 抖音式 Vibe 知识大赏短片：夜曲、寓言两种画风，先出 30 秒样片再做全片<br><sub>👀 看过《鸽子的迷信》《折叠》两段：插画舞台演心理实验、深色连续缩放讲机制，中文排版讲究，完成度很高</sub> | 🆕🀄👀 |
| **A** | 78 | [HeyChengC/wallstreet-explainer](https://github.com/HeyChengC/wallstreet-explainer) [样片](https://github.com/HeyChengC/wallstreet-explainer/blob/HEAD/examples/nvda-vertical/sample.gif) | 1.6k | 2026-10 |  | 财经科技解读短片：真人口播或无人出镜，自动配新闻截图、实拍与图表<br><sub>👀 中文财经解读排版成熟；口播部分用数字人</sub> | 🆕📱🀄👀 |
| **A** | 78 | [njrhts2kvv-star/FredTalk](https://github.com/njrhts2kvv-star/FredTalk) [样片](https://www.fred-fu.com/visual-library) | 587 | 2026-10 | [1406](https://www.bilibili.com/video/BV1qKnv6mE2E) | 把口播稿做成动态视频：可检索动效库 + Remotion 合成并审看关键帧 | 🆕🀄 |
| **A** | 76 | [threerocks/sweety-handdraw-video](https://github.com/threerocks/sweety-handdraw-video) [样片](https://github.com/threerocks/sweety-handdraw-video/releases/download/v1.2/docs--media--snake-story.mp4) | 1.4k | 2026-10 |  | 主题或文章做成逐笔描线、手写字幕、有配音的手绘口播讲解视频<br><sub>👀 中文手绘逐笔描线，画面成熟，适合心理和情绪类讲解</sub> | 🆕🀄👀 |
| **A** | 76 | [liangdabiao/whiteboard-teacher-video](https://github.com/liangdabiao/whiteboard-teacher-video) [样片](https://www.bilibili.com/video/BV1mpn96UE7B/) | 638 | 2026-10 | [1977](https://www.bilibili.com/video/BV1mpn96UE7B) | 把讲解稿变成手绘逐笔绘出的白板讲解视频，五套风格，自动配音效 | 🆕📱🀄 |
| **A** | 74 | [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) [样片](https://vincentwei1021.github.io/video-talkcraft/) | 2.8k | 2026-08 | [1822](https://www.bilibili.com/video/BV1Autp6CE1K) | 口播稿加成品配音，字级对齐后渲出动效字卡解说成片<br><sub>👀 用户报告一次约 150 元的额度事故、线条过细；非商用许可</sub> | 📱🀄⚠️👀 |
| **A** | 73 | [0xS4N4TG/papercut-explainer](https://github.com/0xS4N4TG/papercut-explainer) [样片](https://github.com/0xS4N4TG/papercut-explainer/blob/HEAD/docs/img/hello-reel.gif) | 309 | 2026-10 |  | 分层纸雕风竖屏讲解短片，9 个 skill 加 Remotion 组件库<br><sub>👀 竖屏剪纸风，角色、视差和字幕都做得精致</sub> | 🆕📱👀 |
| **A** | 72 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) [样片](https://github.com/user-attachments/assets/e2771c68-a28c-4459-ac5a-a5b685181eeb) | 4.1k | 2026-09 | [348](https://www.bilibili.com/video/BV1Nnew6TExQ) | 一个主题生成黑底动效图解讲解片，带配音、字幕、章节进度条 | 🀄⚠️ |
| **A** | 72 | [petergyang/video-explainer](https://github.com/petergyang/video-explainer) [样片](https://github.com/user-attachments/assets/bdcc1496-7e1d-4956-844c-dab2d64c10b5) | 850 | 2026-11 |  | 任意主题或文档生成约 1 分钟讲解视频，含动效、插画、3D 三种风格 | 🆕📱 |
| **A** | 70 | [cclank/lanshu-create-ai-presenter-video](https://github.com/cclank/lanshu-create-ai-presenter-video) [样片](https://lanshuagent.com/media/2090436108115136643-yEcbdXq1vqOmVYK3.mp4) | 3.1k | 2026-08 |  | 话题或脚本变讲解视频：数字人讲解员配同步字幕，或选风格化讲解<br><sub>👀 主打数字人讲解员，不是代码动画</sub> | 📱🀄👀 |
| **A** | 70 | [chuspeeism/dashi-animationstyle](https://github.com/chuspeeism/dashi-animationstyle) [样片](https://github.com/chuspeeism/dashi-animationstyle/blob/main/docs/7_手绘笔记.gif) | 518 | 2026-10 |  | 把中文知识口播做成 7 种画风讲解动画，Claude 写 HTML/Canvas 逐帧画 | 🆕🧠🀄 |
| **B** | 69 | [EH-bitcoin/true-story-video](https://github.com/EH-bitcoin/true-story-video) [样片](https://github.com/EH-bitcoin/true-story-video/blob/HEAD/examples/logbook/film.mp4) | 180 | 2026-12 |  | 把原始史料做成短纪录片，含可编辑包与本地审片 | 🆕🀄 |
| **B** | 68 | [SunandBean/paper2video](https://github.com/SunandBean/paper2video) [样片](https://github.com/SunandBean/paper2video/blob/HEAD/docs/demo.gif) | 65 | 2026-10 |  | arXiv 论文转带配音、逐条核实的 1080p 讲解视频，另出竖版短片 | 🆕🧠📱 |
| **B** | 67 | [haiderfarooq3/paper-reel](https://github.com/haiderfarooq3/paper-reel) [样片](https://github.com/haiderfarooq3/paper-reel/blob/HEAD/docs/demo.mp4) | 168 | 2026-10 |  | 一个主题生成剪纸风 9:16 讲解短片，词级字幕，全部本地 | 🆕📱 |
| **B** | 67 | [zeative/motion-educator](https://github.com/zeative/motion-educator) [样片](https://github.com/zeative/motion-educator/blob/HEAD/docs/media/demo.webp) | 156 | 2026-11 |  | 可考证的拆解式科普片，先分镜后渲染1080p60 | 🆕📱 |
| **B** | 65 | [wchhywizd/vibe-knowledge-interactive](https://github.com/wchhywizd/vibe-knowledge-interactive) [样片](https://github.com/wchhywizd/vibe-knowledge-interactive/blob/HEAD/assets/hook-birthday.gif) | 49 | 2026-10 |  | Vibe 知识大赏风知识短片，互动式开场，带 100 条爆款数据与选题<br><sub>👀 中文互动式反常识开场，画面偏暗</sub> | 🆕🀄👀 |
| **B** | 64 | [OneMoh/html-explainer](https://github.com/OneMoh/html-explainer) [样片](https://github.com/user-attachments/assets/8007843c-088d-457c-8550-81ec912e0add) | 353 | 2026-09 |  | 任意主题生成带配音、硬字幕、封面的讲解视频，画面为 HTML 逐帧渲染 | 🀄 |
| **B** | 63 | [Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill) | 1.9k | 2026-11 |  | 带旁白的代码绘制纪录片或解说短片，镜头、图章、数字随人声同步 | 🆕 |
| **B** | 63 | [sirioberati/YouTube-AI-Motion-Graphics](https://github.com/sirioberati/YouTube-AI-Motion-Graphics) [样片](https://github.com/sirioberati/YouTube-AI-Motion-Graphics/blob/HEAD/docs/gifs/D50Venn.gif) | 299 | 2026-10 |  | 74 个 HTML 加 GSAP 的讲解动画板（图表、流程、对比），与配音逐词同步，Chrome 加 FFmpeg 导出 MP4 | 🆕 |
| **B** | 63 | [AzenYes/leaderai-media-toolkit](https://github.com/AzenYes/leaderai-media-toolkit) | 291 | 2026-10 | [1.2 万](https://www.bilibili.com/video/BV1pvnv6ZEyn) | 自媒体技能包：口播文案、口播剪辑，以及从一个选题直接做发光线描风格知识讲解动画 | 🆕📱🀄 |
| **B** | 63 | [GODGOD126/opus-5-5-86-styles-in-motion](https://github.com/GODGOD126/opus-5-5-86-styles-in-motion) | 134 | 2026-10 |  | 选86种风格之一，先出20秒HTML样片再做讲解动画 | 🆕🧠🀄 |
| **B** | 62 | [cth9191/animate](https://github.com/cth9191/animate) | 3.0k | 2026-10 |  | 纯代码画布程序化动画：剪纸、手绘、像素等风格的讲解短片 | 🆕📱 |
| **B** | 62 | [liangdabiao/math-concept-film](https://github.com/liangdabiao/math-concept-film) [样片](https://www.bilibili.com/video/BV1ws4R6fEHh/) | 41 | 2026-08 | [487](https://www.bilibili.com/video/BV1ws4R6fEHh) | 说一个数学概念，得到带中文配音和字幕的 2 到 5 分钟 Manim 动画短片 | 🀄 |
| **B** | 61 | [hi-nikola/hand-drawn-explainer-video-nikola](https://github.com/hi-nikola/hand-drawn-explainer-video-nikola) [样片](https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/main/examples/stroke-story/steve-jobs/steve-jobs-biography.mp4) | 539 | 2026-09 |  | 主题或文稿做成讲一部分画一部分的中文手绘讲解视频，交付 MP4 与字幕 | 🀄 |
| **B** | 61 | [showheyohtaki/motion-explainer](https://github.com/showheyohtaki/motion-explainer) [样片](https://github.com/showheyohtaki/motion-explainer/blob/HEAD/assets/preview.gif) | 84 | 2026-10 |  | 为你的领域做「24 个名词」讲解动画：3 条循环视频加速查表 | 🆕🀄 |
| **B** | 61 | [Cuongyd196/whiteboard-video](https://github.com/Cuongyd196/whiteboard-video) [样片](https://github.com/Cuongyd196/whiteboard-video/raw/main/examples/cho-di-nhan-lai.gif) | 72 | 2026-09 |  | 主题、剧本或 SRT 生成越南语白板手绘视频，手绘笔触跟随旁白 | 🆕 |
| **B** | 60 | [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) [样片](https://github.com/HarleyCoops/Math-To-Manim/blob/HEAD/docs/assets/rosenfeld-vizing-disproof/rosenfeld-vizing-disproof.mp4) | 3.2k | 2025-01 |  | 把数学论文和定理转成 3D Manim 与 Blender 讲解短片 | 🧠 |
| **B** | 60 | [liangdabiao/whiteboard-explainer](https://github.com/liangdabiao/whiteboard-explainer) [样片](https://www.bilibili.com/video/BV1z4YW6UEER/) | 120 | 2026-09 | [472](https://www.bilibili.com/video/BV1z4YW6UEER) | 讲解稿变成真手绘白板动画，笔画逐笔绘制并帧级对齐旁白 | 🀄 |
| **B** | 60 | [jaxxchen003/book-video-factory](https://github.com/jaxxchen003/book-video-factory) | 114 | 2026-07 | [321](https://www.bilibili.com/video/BV1Lm3r6kE9Z) | 中文书评短视频可审计流水线，含双语与纸拼贴风 | 📱🀄 |
| **B** | 60 | [Burntgogi/kar-plain](https://github.com/Burntgogi/kar-plain) [样片](https://github.com/Burntgogi/kar-plain/blob/HEAD/outputs/kar-plain.mp4) | 47 | 2026-10 |  | 一个问题生成文章、图解、网页或 60 秒讲解视频 | 🆕 |
| **B** | 59 | [digitalsamba/agent-video-toolkit](https://github.com/digitalsamba/agent-video-toolkit) [样片](https://www.youtube.com/watch?v=3HjPatdeal4) | 3.0k | 2025-12 |  | Agent 写稿、配音、配图、配乐并渲染的讲解/产品演示/发布说明视频<br><sub>👀 样片只有标题动画，看不出成片质量</sub> | 📱👀 |
| **B** | 59 | [vibe-motion/remotion-code-motion-explainer](https://github.com/vibe-motion/remotion-code-motion-explainer) [样片](https://github.com/vibe-motion/remotion-code-motion-explainer/blob/HEAD/assets/showcase/code-motion-promo-30s.mp4) | 51 | 2026-07 |  | 脚本旁白转可编辑 Remotion 讲解动画，内置 63 个镜头库 | 📱🀄 |
| **B** | 58 | [Azure12355/weilanx-claude-videos](https://github.com/Azure12355/weilanx-claude-videos) | 314 | 2026-10 |  | 全代码写成的手绘、像素风讲解视频，含 50 多期源码与 8 个工作流 skill | 🆕🀄 |
| **B** | 58 | [iart-ai/explainer-video-skills](https://github.com/iart-ai/explainer-video-skills) [样片](https://github.com/iart-ai/explainer-video-skills/blob/HEAD/showcase.gif) | 238 | 2026-06 |  | 30-90秒讲解、回顾、手绘白板与等距动画 | 📱 |
| **B** | 58 | [haiderfarooq3/khan-explainer](https://github.com/haiderfarooq3/khan-explainer) [样片](https://github.com/haiderfarooq3/khan-explainer/blob/HEAD/docs/board.jpg) | 178 | 2026-10 |  | 可汗学院风格板书手绘讲解，笔迹随语音同步 | 🆕📱🀄 |
| **B** | 57 | [Cuongyd196/remotion-cuongit-template](https://github.com/Cuongyd196/remotion-cuongit-template) [样片](https://www.tiktok.com/@cuongit96/video/7680218859495804180) | 273 | 2026-01 |  | 五个 Remotion 技能，做 9:16 科技短视频：话题讲解、GitHub 仓库介绍、A vs B 对比、纸艺 3D | 📱 |
| **B** | 57 | [howoneai/xiaolin-explainer-packaging](https://github.com/howoneai/xiaolin-explainer-packaging) [样片](https://github.com/howoneai/xiaolin-explainer-packaging/raw/main/docs/demo_wall.gif) | 78 | 2026-11 |  | 把出镜口播片段包装成小Lin说风格财经讲解视频的 Remotion skill | 🆕🀄 |
| **B** | 57 | [gnipbao/vibe-zhishi](https://github.com/gnipbao/vibe-zhishi) [样片](https://github.com/gnipbao/vibe-zhishi/blob/HEAD/docs/showcase.jpg) | 25 | 2026-10 |  | 选题到成片的 Vibe 知识大赏抖音知识短片，BGM 卡点，附多平台封面文案<br><sub>👀 看过九期成片封面：质感统一，中文标题排版讲究；规则来自投放数据</sub> | 🆕🀄👀 |
| **B** | 56 | [sitor-ai/frametell](https://github.com/sitor-ai/frametell) [样片](https://github.com/sitor-ai/frametell/blob/main/docs/media/sky-blue.mp4) | 577 | 2026-10 |  | 一句话或资料生成会动页面的讲解视频，本地运行可接任意模型 | 🆕🀄💰 |
| **B** | 56 | [lazypay/Archscribe](https://github.com/lazypay/Archscribe) [样片](https://github.com/lazypay/Archscribe/blob/HEAD/assets/previews/homepage-panorama.gif) | 400 | 2026-06 |  | 由 JSON 生成手绘风动态架构图与流程图：Excalidraw 源文件、PNG 与会动的 GIF | 🀄 |

### 复刻爆款 · Remake a viral video

| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |
|:-:|--:|---|--:|---|--:|---|---|
| **S** | 93 | [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) [样片](https://github.com/JuneYaooo/rea-video/blob/HEAD/docs/cases/videos/salted_egg.mp4) | 18.9k | 2026-10 | [2.4 万](https://www.bilibili.com/video/BV1vEyHz1ENH) | 逐镜头拆解任意视频：拍摄、AI 生成还是代码，及如何复刻<br><sub>👀 原片与复刻并排对比可信；B 站多条实测称赞拆镜头这一步，但还没人晒出复刻成片</sub> | 🆕🀄👀 |
| **A** | 79 | [edenfunf/reelmimic](https://github.com/edenfunf/reelmimic) [样片](https://github.com/edenfunf/reelmimic/blob/HEAD/docs/assets/demo-sugar.gif) | 2.1k | 2026-09 | [29](https://www.bilibili.com/video/BV1UXJa6REAE) | 拆解参考视频的节奏与画风，用多 agent 做同风格的 2D 动画片<br><sub>👀 复刻出的 2D 动画角色可爱、镜头完整</sub> | 🆕🀄👀 |
| **A** | 72 | [blixvip/MotionClone](https://github.com/blixvip/MotionClone) [样片](https://github.com/blixvip/MotionClone/blob/main/docs/images/motionclone-in-action.gif) | 724 | 2026-09 | [286](https://www.bilibili.com/video/BV1Uz421B7Rg) | 参考视频重建为可编辑的 HyperFrames 项目，并对比原片后导出 MP4<br><sub>👀 样片是工具界面演示</sub> | 🀄👀 |
| **A** | 70 | [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 33.3k | 2026-07 | [1.5 万](https://www.bilibili.com/video/BV1UnCazcEYF) | 给 agent 一套视频工作流语言，克隆爆款视频并替换内容 | 🀄🧪 |
| **A** | 70 | [nexu-io/openmotion](https://github.com/nexu-io/openmotion) | 19.9k | 2026-05 | [2085](https://www.bilibili.com/video/BV1ygkBzMEDB) | 上传参考视频或贴链接，agent 用 HTML 复刻并换成自己内容 | 🀄 |
| **B** | 67 | [kodlaciz/yumurta-stili](https://github.com/kodlaciz/yumurta-stili) [样片](https://github.com/kodlaciz/yumurta-stili/blob/HEAD/ornek/is-odasi.mp4) | 120 | 2026-11 |  | 按实测数据复刻蛋头2D人物加3D世界的竖屏故事短片 | 🆕📱 |
| **B** | 65 | [PopostAI/popost](https://github.com/PopostAI/popost) [样片](https://github.com/PopostAI/popost/releases/download/readme-media-20261214/case-t02-remake.mp4) | 255 | 2026-11 |  | 粘贴社交链接，复刻爆款视频与图文轮播 | 🆕🀄 |
| **B** | 58 | [fendouai/ViralForge](https://github.com/fendouai/ViralForge) [样片](https://cdn.jsdelivr.net/gh/fendouai/ViralForge@main/public/media/en/glow.mp4) | 583 | 2026-11 |  | 拆解爆款视频脚本生成 Viral DNA 报告，替换产品后导出可编辑工程与 10 个变体 | 🆕🀄 |

### MV与音乐 · Music videos

| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |
|:-:|--:|---|--:|---|--:|---|---|
| **B** | 68 | [enraidev/lyricsenrai](https://github.com/enraidev/lyricsenrai) [样片](https://youtu.be/HwTq25rbjhs) | 90 | 2026-12 |  | VS Code 风格动感歌词竖屏视频，120fps | 🆕📱 |
| **B** | 68 | [SyanChen7/dancing-notes](https://github.com/SyanChen7/dancing-notes) [样片](https://github.com/user-attachments/assets/d2bd6c9f-3c6a-42d2-ac9a-dcbd1495ab67) | 45 | 2026-10 | [170](https://www.bilibili.com/video/BV11Uxh6cEMo) | 发光小球沿曲谱符头跳跃的 3D 曲谱动画 | 🆕🀄 |
| **B** | 66 | [EGSECDA/vocaloid-style-mv-pipeline](https://github.com/EGSECDA/vocaloid-style-mv-pipeline) [样片](https://github.com/EGSECDA/vocaloid-style-mv-pipeline/blob/HEAD/docs/images/demo_16x9.mp4) | 348 | 2026-10 |  | 给歌曲和歌词做 V 家手书风歌词 MV：Canvas2D 与 WebGL2 逐帧渲染，含 Blender 卡通 3D 镜头 | 🆕📱🀄 |
| **B** | 66 | [wish-motion/skills](https://github.com/wish-motion/skills) [样片](https://github.com/wish-motion/skills/blob/HEAD/music-mv/docs/style-ink-wash.gif) | 255 | 2026-10 |  | 纯代码音乐 MV（10 种画风）、Claude 同款几何宣传片、CC0 真乐器配乐三个技能 | 🆕🀄 |
| **B** | 65 | [10291124jcjc-dotcom/pixel-rpg-mv-skill](https://github.com/10291124jcjc-dotcom/pixel-rpg-mv-skill) [样片](https://github.com/10291124jcjc-dotcom/pixel-rpg-mv-skill/raw/main/docs/demo_unsent_draft.mp4) | 57 | 2026-12 |  | 纯代码生成 16 位像素 RPG 风歌词 MV，1280x720 24fps，中文卡拉 OK 字幕 | 🆕🀄 |
| **B** | 62 | [Joker-chichi/claude-mv-skill](https://github.com/Joker-chichi/claude-mv-skill) | 301 | 2026-10 |  | 用 p5.js 和 p5.brush 程序化画手绘水彩动画，做卡点 MV 和逐字卡拉OK歌词视频 | 🆕🧠🀄 |
| **B** | 62 | [makevoid/motion-graphics-music-video-skill](https://github.com/makevoid/motion-graphics-music-video-skill) [样片](https://youtu.be/MLxQCXH5-5o) | 244 | 2026-09 |  | 给歌曲加提示词，出动效角色音乐MV | 🆕🧠💰 |
| **B** | 58 | [lintsinghua/paint-mv-skills](https://github.com/lintsinghua/paint-mv-skills) [样片](https://github.com/lintsinghua/paint-mv-skills/blob/HEAD/demo/midnight-studio.mp4) | 113 | 2026-09 |  | 一首歌加歌词生成手绘水彩动画MV，p5.brush 无头 Chrome 逐帧渲染 | 🆕🀄 |

### 动效与风格 · Motion graphics & styles

| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |
|:-:|--:|---|--:|---|--:|---|---|
| **S** | 98 | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) [样片](https://github.com/lemomo-ai/lemo-opuscar/releases/download/films/swiss-motion.mp4) | 29.5k | 2026-09 | [19.7 万](https://www.bilibili.com/video/BV1xFnt6zE3K) | 99 种电影风格库，选一个风格，agent 用代码做出短片<br><sub>👀 瑞士平面风样片排版讲究、节奏清楚，99 种风格各有 demo</sub> | 🆕🧠📱🀄👀 |
| **S** | 94 | [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) [样片](https://vincentwei1021.github.io/mg-styles-15/) | 4.9k | 2026-10 | [198](https://www.bilibili.com/video/BV1mwxk6wEuW) | 15 种 MG 动态设计风格，各一支 10 秒成片，附提示词和完整源码<br><sub>👀 15 种 MG 风格差异明显，可当风格参照</sub> | 🆕🧠📱🀄👀 |
| **S** | 88 | [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) [样片](https://github.com/alchaincyf/huashu-design/releases/download/v3.0.0/launch-3.0.mp4) | 32.2k | 2026-04 | [15.5 万](https://www.bilibili.com/video/BV1QQEN6mEgH) | 一句话让 agent 做产品发布动画、可点击原型、PPT 和信息图<br><sub>👀 中文版式和动画完成度高，视频只是其中一项能力</sub> | 🀄👀 |
| **A** | 85 | [alchaincyf/huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) [样片](https://github.com/alchaincyf/huashu-art-motion/blob/HEAD/assets/showcase/monet.gif) | 8.7k | 2026-10 | [1185](https://www.bilibili.com/video/BV14dp86dEhE) | 让 agent 把 36 种艺术风格做成会动的画作和讲解动画<br><sub>👀 首页样片是像素游戏仿作，看不出讲解能力</sub> | 🆕🀄👀 |
| **S** | 85 | [alchaincyf/huashu-motion](https://github.com/alchaincyf/huashu-motion) [样片](https://github.com/alchaincyf/huashu-motion/blob/HEAD/docs/media/hero.gif) | 3.7k | 2026-10 | [174](https://www.bilibili.com/video/BV1H7np6QEYW) | agent 做产品发布 MG 动画、配乐，并在浏览器里点帧改稿<br><sub>👀 产品发布片质感好，偏商业宣传</sub> | 🆕🧠🀄👀 |
| **A** | 80 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) [样片](https://github.com/ConardLi/garden-skills/blob/HEAD/dist/imgs/motion-showreel/afterglow.webp) | 16.7k | 2026-04 | [34.3 万](https://www.bilibili.com/video/BV1f94c6uEr3) | Agent Skills 合集，含代码渲染短视频 motion-showreel 与网页演示视频 skill<br><sub>👀 用户有人认可，也有人说有 AI 味、导出卡死</sub> | 🀄👀 |
| **A** | 80 | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) [样片](https://github.com/artemnovitckii/claude-animation-skills/blob/HEAD/docs/all-styles.gif) | 2.7k | 2026-11 |  | 十六种风格竖屏动画 skill：PS2、Sims、Roblox、Vox 拼贴等<br><sub>👀 16 种竖屏风格，样片丰富且各不相同</sub> | 🆕📱👀 |
| **A** | 79 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) [样片](https://vincentwei1021.github.io/video-shotcraft/showcase.html) | 27.0k | 2026-07 | [1363](https://www.bilibili.com/video/BV15TKh6hECF) | 抓取真实页面，套用镜头配方库，用 Remotion 做产品宣传片 | 🀄 |
| **A** | 79 | [fourzkw/dsh-drawai](https://github.com/fourzkw/dsh-drawai) [样片](https://fourzkw.github.io/dsh-drawai/#tour) | 1.1k | 2026-09 | [3.8 万](https://www.bilibili.com/video/BV199JB6EEXV) | 在 DeepSeek Harness 里与 AI 共改同一工程：画图、MG 动画、产品演示、剪辑 | 🀄 |
| **A** | 79 | [HRuiCcc/RuiC-motion-reel](https://github.com/HRuiCcc/RuiC-motion-reel) [样片](https://github.com/HRuiCcc/RuiC-motion-reel/blob/HEAD/docs/films/promo-deepseek-24s.mp4) | 211 | 2026-09 | [1436](https://www.bilibili.com/video/BV19vHh6KE1w) | 一句话生成动效宣传片，画面与配乐全由代码产出<br><sub>👀 MG 宣传片中规中矩</sub> | 🆕📱🀄👀 |
| **A** | 78 | [alexgreensh/anidoodle](https://github.com/alexgreensh/anidoodle) [样片](https://github.com/alexgreensh/anidoodle/blob/HEAD/assets/readme/lesson.mp4) | 3.1k | 2026-09 | [329](https://www.bilibili.com/video/BV1cikqzaEki) | 32 种手绘风格的插画、绘制延时、短片和讲解，由代码逐笔画出 | 🆕📱 |
| **A** | 77 | [gnipbao/story-to-handdrawn-video](https://github.com/gnipbao/story-to-handdrawn-video) [样片](https://story-handdrawn-style-library.vercel.app/demo/) | 2.6k | 2026-07 | [691](https://www.bilibili.com/video/BV1Bzgd6JEWx) | 中文故事或图片生成 3:4 竖屏手绘日记漫画动画，可逐层绘制或翻书<br><sub>👀 中文手绘多种画风切换，画面好看（插图由生图模型出）</sub> | 📱🀄👀 |
| **A** | 75 | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) [样片](https://github.com/iart-ai/motion-skills/blob/HEAD/iart-showcase.gif) | 3.1k | 2026-06 |  | 教 agent 做 MG 动画、图表动画、竖屏短视频和口播 B-roll 的技能包<br><sub>👀 样片风格多、色彩和字体完成度高</sub> | 🧠📱🧪👀 |
| **A** | 74 | [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) [样片](https://github.com/charlie947/motion-graphics-skills/blob/HEAD/assets/readme/demo-launch.gif) | 1.0k | 2026-09 |  | 15 个 skill：发布片、动态图表、环形 GIF、Reel 导出等纯代码动效 | 🆕🧠📱🧪 |
| **A** | 73 | [feitangyuan/onetake](https://github.com/feitangyuan/onetake) [样片](https://github.com/feitangyuan/onetake/blob/HEAD/assets/hero-2.gif) | 5.2k | 2026-09 |  | 一镜到底的产品发布片、预告片、功能演示动效 | 🆕🀄⚠️🧪 |
| **A** | 73 | [ythx-101/live-panel-skill](https://github.com/ythx-101/live-panel-skill) [样片](https://github.com/ythx-101/live-panel-skill/blob/main/examples/loop-poteto/preview-dark.webp) | 886 | 2026-10 |  | 一个 JSON 配置渲染成会动的架构图/信息图 mp4，适合 X 与小红书 | 🆕📱🀄 |
| **A** | 73 | [liyupi/ai-promo-video-maker](https://github.com/liyupi/ai-promo-video-maker) [样片](https://github.com/liyupi/ai-promo-video-maker/blob/main/docs/images/showcase.gif) | 543 | 2026-10 | [5](https://www.bilibili.com/video/BV1T9Ww6EEhT) | 一句话让 AI 调研产品、截图、卡点剪辑、配旁白，交付 4K 宣传片 | 🆕🧠📱🀄 |
| **A** | 72 | [JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation) [样片](https://github.com/JDhruv14/line-art-animation/blob/HEAD/media/village.gif) | 1.7k | 2026-11 |  | SVG 线稿动画场景（人物行走、日夜循环），可逐帧捕获渲染成视频 | 🆕 |
| **A** | 72 | [JamesDimachkie/make-the-film](https://github.com/JamesDimachkie/make-the-film) [样片](https://x.com/Jimosax/status/2127275816841310270) | 832 | 2026-11 |  | 57 行 agent 技能：用自写渲染器代码做同步音画的短片与动效片 | 🆕 |
| **A** | 72 | [actionow-ai/vvv](https://github.com/actionow-ai/vvv) [样片](https://github.com/actionow-ai/vvv/blob/main/docs/assets/album-vertical.mp4) | 592 | 2026-10 |  | 可复用的婚礼视频模板，agent 套用做卡点相册、片头等，含 9:16 版 | 🆕📱🀄 |
| **A** | 71 | [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) [样片](https://github.com/howseen-ai/claude-motion-design/blob/HEAD/examples/howseen-launch/preview.gif) | 955 | 2026-09 |  | 纯代码 HTML 加 Playwright 加 ffmpeg，做卡点发布片，含逐帧复刻模式 | 🆕🧠🧪 |
| **A** | 71 | [lemomo-ai/lemo-animi](https://github.com/lemomo-ai/lemo-animi) [样片](https://github.com/lemomo-ai/lemo-animi/releases/download/films/bobo-pancake.mp4) | 603 | 2026-11 | [733](https://www.bilibili.com/video/BV13gyfz2ERU) | 一句话用 Codex 做定格动画短片，八种材质风格，木偶由生图模型绘制 | 🆕🀄💰 |
| **A** | 71 | [YIAN6557/eian-riso-broll](https://github.com/YIAN6557/eian-riso-broll) [样片](https://github.com/YIAN6557/eian-riso-broll/blob/HEAD/demo/number.gif) | 380 | 2026-10 | [49](https://www.bilibili.com/video/BV1yo4u6uET9) | 口播稿转孔版双色风信息动画，输出 1080x1920 竖屏 mp4 | 🆕📱🀄 |
| **A** | 71 | [BubbleBrainBB/BB-Video](https://github.com/BubbleBrainBB/BB-Video) [样片](https://github.com/BubbleBrainBB/BB-Video/releases/download/samples/whiteboard.mp4) | 288 | 2026-10 |  | 44 种风格的纯代码视频技能：白板讲解、网站宣传片、皮影、水墨等，含配音字幕配乐<br><sub>👀 中文白板风，画面偏素</sub> | 🆕📱🀄👀 |
| **A** | 70 | [nexu-io/html-video](https://github.com/nexu-io/html-video) | 5.0k | 2026-05 | [883](https://www.bilibili.com/video/BV1yTE76TEJw) | agent 选模板填内容，用 HTML 动画经无头 Chromium 和 ffmpeg 渲染成 MP4 | 🀄 |
| **A** | 70 | [nolangz/pixel2motion](https://github.com/nolangz/pixel2motion) [样片](https://nolangz.github.io/pixel2motion/) | 2.8k | 2026-06 | [5648](https://www.bilibili.com/video/BV1aLbD6KEus) | 把位图 logo 转成 SVG 并生成 logo 动画、HTML 展示与 GIF 预览 |  |
| **A** | 70 | [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) [样片](https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-2-launch.mp4) | 1.9k | 2026-09 |  | Remotion 导演式发布片、更新视频、预告，附 192 个成品动效 | 🆕 |
| **A** | 70 | [deenukhan/animation-styles](https://github.com/deenukhan/animation-styles) [样片](https://github.com/deenukhan/animation-styles/blob/HEAD/media/videos/01_whiteboard.mp4) | 405 | 2026-11 |  | 39 种画风（白板、水墨、浮世绘、像素等）的纯代码 5 秒动画，Claude 按所选画风重讲你的故事 | 🆕📱 |
| **B** | 69 | [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) [样片](https://github.com/Barty-Bart/motion-graphics/blob/HEAD/docs/explainer-default.gif) | 1.8k | 2026-09 |  | 六个 skill：口播 B-roll、产品发布片、产品演示、一镜到底故事、音效 | 🆕🧪 |
| **B** | 69 | [8533502-dev/deepseek-opus-motion-skill](https://github.com/8533502-dev/deepseek-opus-motion-skill) [样片](https://github.com/8533502-dev/deepseek-opus-motion-skill/blob/HEAD/docs/media/images/qingshan-side-by-side.gif) | 111 | 2026-10 |  | 让 DeepSeek 按 Opus 流程做 Remotion 动效片 | 🆕🧠🀄 |
| **B** | 68 | [langchain-ai/design-agent](https://github.com/langchain-ai/design-agent) [样片](https://www.youtube.com/watch?v=emId9_O2sU8) | 818 | 2026-10 |  | 聊天驱动的设计 agent：品牌静图、幻灯片、图表与 HyperFrames 动效片 | 🆕🧠🀄💰 |
| **B** | 68 | [threeaus/creator-style-kit](https://github.com/threeaus/creator-style-kit) [样片](https://github.com/threeaus/creator-style-kit/releases/latest) | 64 | 2026-10 |  | 18 套 9:16 竖屏 HyperFrames 风格，含字体配色音效，内容一键套用<br><sub>👀 竖屏数据卡风格多，偏模板</sub> | 🆕📱🀄👀 |
| **B** | 67 | [blixvip/html-anime](https://github.com/blixvip/html-anime) [样片](https://github.com/blixvip/html-anime/blob/HEAD/media/film.mp4) | 284 | 2026-09 |  | 写一句剧情，让 agent 用 HTML 逐帧画出日式赛璐珞风动画短片，HyperFrames 渲染 | 🆕📱 |
| **B** | 66 | [AbubakrChan/product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) [样片](https://github.com/AbubakrChan/product-launch-motion/releases/download/v2.0.0/launch-film-1080p60.mp4) | 615 | 2026-07 |  | 贴网址出产品发布视频：一个形状不切镜，光标驱动变化，卡点音效，60 帧 | 🧠 |
| **B** | 66 | [pengchujin/livecanvas](https://github.com/pengchujin/livecanvas) [样片](https://github.com/pengchujin/livecanvas/blob/main/docs/demos/zh/xiaomi.mp4) | 570 | 2026-09 |  | 一句话做成带封面与动画的 Live 图，Remotion 渲染并导出 Live Photo 资源 | 🆕🀄 |
| **B** | 66 | [mromidev/claude-blender-skills](https://github.com/mromidev/claude-blender-skills) [样片](https://www.youtube.com/watch?v=ZN-Ugd-4HDM) | 374 | 2026-10 |  | 让 Claude 在 Blender 里规划、建模、打光、动画并渲染写实 3D 短片（夜景无人机、森林、雪夜车片） | 🆕 |
| **B** | 66 | [iart-ai/javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills) [样片](https://github.com/iart-ai/javascript-animation-skills/blob/HEAD/showcase.gif) | 99 | 2026-09 |  | 纯JS画布逐帧动画短片，含代码合成配乐 | 🆕🧠 |
| **B** | 66 | [OrenFang/orencut](https://github.com/OrenFang/orencut) [样片](https://github.com/OrenFang/orencut/blob/HEAD/docs/orencut-showcase.gif) | 99 | 2026-11 |  | 33个可编辑静音动效组件，浏览器预览改标题并导出MP4 | 🆕📱🀄 |
| **B** | 66 | [WoYun520/codefilm-studio](https://github.com/WoYun520/codefilm-studio) [样片](https://raw.githubusercontent.com/WoYun520/codefilm-studio/main/assets/readme/cover.webp) | 87 | 2026-12 |  | 33 套纯代码 WebGL2 与 Canvas 宣传片风格包，输出 1080p60 产品发布片 | 🆕🀄 |
| **B** | 66 | [muchuanhung/make-demo-video](https://github.com/muchuanhung/make-demo-video) [样片](https://github.com/muchuanhung/make-demo-video/blob/HEAD/examples/showreel) | 47 | 2026-11 |  | 把仓库、网址、PDF 或文字做成演示视频（MP4+GIF），可改分镜重渲 | 🆕📱🀄 |
| **B** | 66 | [acooldora/launch-video-skills](https://github.com/acooldora/launch-video-skills) [样片](https://github.com/acooldora/launch-video-skills/blob/HEAD/examples/compare/compare-1.mp4) | 42 | 2026-12 |  | 产品网址生成 20 秒 1080p 60fps 发布片，附 7 组前后对比 | 🆕🧠 |
| **B** | 65 | [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) [样片](https://github.com/Tejashmakwana/motionmaxxing/blob/HEAD/docs/media/hero.mp4) | 2.2k | 2026-10 |  | 把 AI 做的平庸视频改成动效设计师水准的品牌发布片、字体动画 | 🆕 |
| **B** | 65 | [derek-zhuolin/motion-skill](https://github.com/derek-zhuolin/motion-skill) [样片](https://github.com/derek-zhuolin/motion-skill/releases/download/v1.1.0-beta.1/motion-skill-reference.mp4) | 144 | 2026-10 |  | 文案或录音编排成实拍混剪加MG动效的中文字幕视频，Remotion 工程 | 🆕📱🀄 |
| **B** | 65 | [imMamdouhaboammar/motion-graphics-skills](https://github.com/imMamdouhaboammar/motion-graphics-skills) [样片](https://github.com/user-attachments/assets/908e651d-f5f5-431c-afaa-ac5dd38100d4) | 89 | 2026-09 |  | 64 个动效 skill，Claude Code 或 Codex 驱动 HyperFrames 做品牌片、宣传片、字体动画 | 🆕🧠📱 |
| **B** | 65 | [mografy/mografy](https://github.com/mografy/mografy) [样片](https://github.com/mografy/mografy/raw/refs/heads/main/docs/media/mografy-intro.mp4) | 87 | 2026-10 |  | Claude Code 或 Codex 写 Canvas 代码做动效片，本地编辑器预览并导出 MP4、Lottie、SVGA<br><sub>👀 样片是界面演示，成片很简单</sub> | 🆕📱🀄👀 |
| **B** | 65 | [axtonliu/video-illustrator](https://github.com/axtonliu/video-illustrator) [样片](https://youtu.be/9zBcFp49VeU) | 54 | 2026-09 |  | 用你的旁白和真实素材（书封、截图）做 20-60 秒六种风格的短片 | 🆕🧠🀄 |
| **B** | 65 | [Zane-0x5a/remotion-director](https://github.com/Zane-0x5a/remotion-director) [样片](https://cdn.jsdelivr.net/gh/Zane-0x5a/remotion-director@master/docs/assets/promos/hero-opus-5-5-a.mp4) | 52 | 2026-06 |  | 一句话需求，AI 自己设计并渲染出完整动效短片<br><sub>👀 大字排版张力强</sub> | 🧠📱🀄👀 |
| **B** | 64 | [vibe-motion/skills](https://github.com/vibe-motion/skills) [样片](https://img.laosunwendao.com/skill-uploads/916118e2be5c4b33a8c16f35a3b12200.gif) | 2.8k | 2026-03 |  | 一组动效 skill：透视错觉、K线、黑胶、3D 地球、品牌发布片等<br><sub>👀 低多边形 3D 场景好看</sub> | 🀄🧪👀 |
| **B** | 64 | [motalim-ai/motion-starter-kit](https://github.com/motalim-ai/motion-starter-kit) [样片](https://youtu.be/yreYVMWULLc) | 78 | 2026-10 |  | 阿拉伯语 README：给 agent 仓库链接加一句话，按 10 种风格用 Remotion 做动画片 | 🆕📱 |
| **B** | 64 | [Phantom-Con-Artist/unparalleled-motion-design](https://github.com/Phantom-Con-Artist/unparalleled-motion-design) [样片](https://github.com/Phantom-Con-Artist/unparalleled-motion-design/raw/media/sett-film.gif) | 65 | 2026-12 |  | 让 agent 导演而非幻灯片式动效片：调研、分镜、10 个测试过的转场配方 | 🆕📱 |
| **B** | 64 | [every-app/video-skills](https://github.com/every-app/video-skills) [样片](https://www.youtube.com/watch?v=-szATdhtdDI) | 45 | 2026-10 |  | 产品演示与预告片：故事板加你的旁白录音，Agent 做动画 | 🆕🧠 |
| **B** | 63 | [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) [样片](https://github.com/pyang5166/gbro-collage-broll/blob/HEAD/assets/demo-purple.gif) | 2.1k | 2026-07 | [144](https://www.bilibili.com/video/BV129KV6KE2x) | 把约 5 秒口播压成半调纸拼贴组装动画 B-roll，默认 9:16 | 📱🀄💰 |
| **B** | 63 | [Kianzzz/xilo-opus-video](https://github.com/Kianzzz/xilo-opus-video) | 489 | 2026-09 |  | Claude 先给三个方案和预览，确认后用代码（Canvas、WebGL、Remotion 等）渲染动效短片 | 🆕🧠📱🀄 |
| **B** | 63 | [soyenriquerocha/motion-architect](https://github.com/soyenriquerocha/motion-architect) [样片](https://github.com/soyenriquerocha/motion-architect/raw/main/docs/demo.gif) | 64 | 2026-10 |  | 西语 Claude Code 代理：喂参考视频与品牌，Remotion 出 9:16、16:9、1:1、4:5 动效 | 🆕📱 |
| **B** | 62 | [tugrawork-creator/saas-motion-kit](https://github.com/tugrawork-creator/saas-motion-kit) [样片](https://github.com/tugrawork-creator/saas-motion-kit/releases/tag/v2.1) | 347 | 2026-09 |  | 软件产品宣传与动效视频工具包：110 套视觉主题、24 种转场图谱，用 HyperFrames 与 Claude Code 制作 | 🆕 |
| **B** | 62 | [unclejobs-ai/motion-video-skill](https://github.com/unclejobs-ai/motion-video-skill) [样片](https://github.com/unclejobs-ai/motion-video-skill/blob/HEAD/docs/assets/hero-clip.gif) | 186 | 2026-10 |  | 15-90秒动效/角色宣传片，七阶段质检 | 🆕 |
| **B** | 62 | [SpaceZephyr/map-motion](https://github.com/SpaceZephyr/map-motion) [样片](https://github.com/SpaceZephyr/map-motion/blob/HEAD/docs/media/vlog_locate_dali.webp) | 145 | 2026-10 |  | 基于高德真实数据的地图动效视频：vlog片头、徒步海拔、自驾、航线、3D地形 | 🆕📱🀄 |
| **B** | 62 | [Changroro/code-video](https://github.com/Changroro/code-video) [样片](https://github.com/Changroro/code-video/raw/main/docs/hero-45s.mp4) | 71 | 2026-09 |  | 研究主题后，用 HTML Canvas 逐帧画出手绘或 8-bit 风 MP4，含合成配乐 | 🆕🧠 |
| **B** | 61 | [Remocn/remocn](https://github.com/Remocn/remocn) [样片](https://cdn.remocn.dev/videos/remocn-v3.mp4) | 2.2k | 2026-04 |  | 935 个 Remotion 组件加 Agent 插件，做产品演示、发布片、更新日志视频 |  |
| **B** | 61 | [GTKottman/mortiflix-oss](https://github.com/GTKottman/mortiflix-oss) [样片](https://youtu.be/53bRoQENmSA) | 721 | 2026-10 |  | Claude 分阶段做动效视频，每阶段你来批准，含竖屏社媒短片 | 🆕📱💰 |
| **B** | 61 | [aaitor/skill-video-studio](https://github.com/aaitor/skill-video-studio) [样片](https://youtu.be/H6npd3uuqls) | 414 | 2026-08 |  | 录制真实产品操作，用 HyperFrames 加片头、章节、CTA，做产品演示视频 |  |
| **B** | 61 | [mattypark/Motion-graphics-skill](https://github.com/mattypark/Motion-graphics-skill) [样片](https://www.instagram.com/reel/DeImcItix7Z/) | 280 | 2026-10 |  | 用代码渲染动效视频：MG 动画、口播素材剪辑、3D 产品镜头、配音与音效混音 | 🆕📱 |
| **B** | 61 | [hughminhphan/motion-kit](https://github.com/hughminhphan/motion-kit) [样片](https://github.com/hughminhphan/motion-kit/raw/main/examples/before-after/before-after.gif) | 56 | 2026-11 |  | 让 agent 像动画师一样给 HyperFrames 与 GSAP 动效：按距离定时长、反应式错落 | 🆕 |
| **B** | 61 | [byungjunjang/motion-graphic-video](https://github.com/byungjunjang/motion-graphic-video) [样片](https://github.com/byungjunjang/motion-graphic-video/blob/HEAD/docs/media/promo.mp4) | 48 | 2026-11 |  | 参考 216 条动效样本，Claude Code/Codex 做模式图形介绍片 | 🆕 |
| **B** | 60 | [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) | 3.8k | 2026-09 |  | 让 agent 当动效设计师，做开场、宣传、产品演示和讲解的单个 HTML 动画 | 📱 |
| **B** | 60 | [gongnyang/awesome-ai-motion](https://github.com/gongnyang/awesome-ai-motion) [样片](https://github.com/gongnyang/awesome-ai-motion/blob/HEAD/docs/hero.gif) | 412 | 2026-09 |  | 637 条动效技法的指南与 skill，附参考片段和配方，可本地渲染 | 🆕 |
| **B** | 60 | [Hype-yolo/claude-motion-skill](https://github.com/Hype-yolo/claude-motion-skill) [样片](https://hypeyolo.com/motion/) | 183 | 2026-10 |  | 按题目检索源码案例，改编成代码动画短片 | 🆕🀄 |
| **B** | 60 | [revfactory/showreel](https://github.com/revfactory/showreel) [样片](https://github.com/revfactory/showreel/releases/download/v1.0.0/showreel-promo-120s.mp4) | 80 | 2026-10 |  | Claude Code skill：一句话生成韩语 motion graphics 片，含调研、旁白、配乐、渲染与质检 | 🆕 |
| **B** | 60 | [zhouyuechuan2025-ui/aipacking](https://github.com/zhouyuechuan2025-ui/aipacking) [样片](https://cdn.jsdelivr.net/gh/zhouyuechuan2025-ui/aipacking@main/docs/assets/guide/guide.mp4) | 75 | 2026-08 |  | 给 16:9 真人口播 MP4 与 SRT 加标题、流程图、章节轴等画面包装 | 🀄 |
| **B** | 60 | [klsoen/opus-js-animations](https://github.com/klsoen/opus-js-animations) [样片](https://github.com/klsoen/opus-js-animations/blob/HEAD/docs/shaml-opening-2.8s.gif) | 42 | 2026-09 |  | 导演式流程：听音频、出分镜，再用 JavaScript 逐帧渲染成片 | 🆕🧠 |
| **B** | 59 | [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) [样片](https://github.com/haidrrrry/claude-remotion-skill/raw/main/demo.mp4) | 1.8k | 2026-06 |  | Remotion 动效 skill：Logo 动画、竖屏 Reels、字幕、产品讲解视频<br><sub>👀 样片只有一个标题动画，看不出能力</sub> | 📱👀 |
| **B** | 59 | [kingselyjoe/video-shotcraft-dsh](https://github.com/kingselyjoe/video-shotcraft-dsh) [样片](https://youtu.be/gcVvRM_P3SM) | 229 | 2026-08 |  | 电影感产品宣传片，152张镜头配方卡与模板 | 🀄 |
| **B** | 59 | [rjmahesh/ui-redline-walkthrough](https://github.com/rjmahesh/ui-redline-walkthrough) [样片](https://github.com/rjmahesh/ui-redline-walkthrough/raw/main/examples/chat-response-redesign.mp4) | 68 | 2026-11 |  | 前后对比 UI 截图转红线批注动画，导出 HTML 与 MP4 | 🆕 |
| **B** | 59 | [pyang5166/gbro-collage-info](https://github.com/pyang5166/gbro-collage-info) [样片](https://github.com/pyang5166/gbro-collage-info/blob/HEAD/demo/drawer.gif) | 58 | 2026-08 |  | 口播稿转半调纸拼贴信息动画，输出 1080x1920 竖屏 mp4 带拟音 | 📱🀄 |
| **B** | 59 | [Wexexortexort/horizon-arc-film-opus5.5](https://github.com/Wexexortexort/horizon-arc-film-opus5.5) [样片](https://github.com/Wexexortexort/horizon-arc-film-opus5.5/blob/HEAD/examples/hero_showcase.jpg) | 4 | 2026-12 | [288](https://www.bilibili.com/video/BV154yNzKEZ8) | 纯 Python+FFmpeg 的曲面地平线风格电影感短片，含两种视觉模式 | 🆕🧠🀄 |
| **B** | 58 | [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | 3.7k | 2026-09 |  | 用 p5.js 和 p5.brush 让 Claude 做角色动画的起步套件，输出 MP4 | 🆕🧠 |
| **B** | 58 | [tuzhechen2005/opus-video-skills](https://github.com/tuzhechen2005/opus-video-skills) | 644 | 2026-09 |  | Claude Code 技能：全程用代码画画面和音乐，做手绘动画与字效 MV | 🆕🧠🀄 |
| **B** | 58 | [Remocn/remocn-studio](https://github.com/Remocn/remocn-studio) [样片](https://github.com/Remocn/remocn-studio/blob/HEAD/docs/assets/remocn-studio.gif) | 254 | 2026-10 |  | 桌面应用：描述一句话，自己的编程 agent 生成真正的 Remotion 项目，实时预览并导出 mp4 | 🆕 |
| **B** | 57 | [cclank/lanshu-animated-architecture-diagram](https://github.com/cclank/lanshu-animated-architecture-diagram) [样片](https://github.com/cclank/lanshu-animated-architecture-diagram/blob/HEAD/assets/previews/claude-loops.gif) | 1.1k | 2026-06 |  | 一份 JSON 生成黑底手绘风动态架构图，输出 Excalidraw、PNG、动图 GIF |  |
| **B** | 57 | [op7418/guizang-product-video-skill](https://github.com/op7418/guizang-product-video-skill) | 1.0k | 2026-09 |  | 读代码库复用真实产品组件，做软件更新宣传片并写配乐、音效 | 🀄🧪 |
| **B** | 57 | [maobao-ai/banana3-3d-poster](https://github.com/maobao-ai/banana3-3d-poster) [样片](https://github.com/maobao-ai/banana3-3d-poster/blob/HEAD/assets/showcase_trio.png) | 192 | 2026-12 |  | 单张商品图或人像拆层，生成60fps 3D动态海报 | 🆕📱🀄💰 |
| **B** | 57 | [sub-level/marketing-videos](https://github.com/sub-level/marketing-videos) [样片](https://www.youtube.com/watch?v=5LKApvTGNPg) | 92 | 2026-07 |  | Claude Code 写 Remotion 营销片，配AI素材 | 📱 |
| **B** | 57 | [dev-isaacmello/extreme-motion-design](https://github.com/dev-isaacmello/extreme-motion-design) [样片](https://github.com/dev-isaacmello/extreme-motion-design/raw/main/docs/media/apresentacao-2.0.gif) | 78 | 2026-10 |  | Remotion 写动效片，配旁白、授权配乐和音效，交付前量化质检 | 🆕 |
| **B** | 57 | [satyaxbt/reel-skills](https://github.com/satyaxbt/reel-skills) [样片](https://github.com/satyaxbt/reel-skills/blob/HEAD/README.md) | 44 | 2026-12 |  | 66 种视频风格包，每包带 24 秒示例、代码和分镜 | 🆕📱 |
| **B** | 56 | [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) [样片](https://github.com/user-attachments/assets/056b46e9-7379-4e71-b825-20fb9f8e9555) | 3.6k | 2026-04 |  | 基于 HyperFrames 的剪辑与动效套件：去停顿、加字幕、做 MG 动画 |  |
| **B** | 56 | [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) [样片](https://github.com/iart-ai/motion-design-skills/blob/HEAD/showcase.gif) | 327 | 2026-06 |  | 动效设计技能包：时间曲线、字体、色彩、AE 与 Remotion 渲染、Logo 动画、动态背景 |  |
| **B** | 56 | [noamdorr/saas-product-demo-video](https://github.com/noamdorr/saas-product-demo-video) [样片](https://www.youtube.com/watch?v=84dbi9LvWwM) | 96 | 2026-05 |  | 20-60秒SaaS产品演示片：还原真实UI、节拍剪辑 | 🧠 |
| **B** | 56 | [Mort1d/motion-graphics-skills](https://github.com/Mort1d/motion-graphics-skills) [样片](https://github.com/Mort1d/motion-graphics-skills/blob/HEAD/media/demo.mp4) | 91 | 2026-09 |  | 给链接或素材，agent 导演、写码动画、配原创音乐，渲染推广片 | 🆕 |
| **B** | 56 | [krisyangdev/motionboard](https://github.com/krisyangdev/motionboard) [样片](https://media.motionboard.app/launch-motionboard-motionboard.mp4) | 82 | 2026-07 |  | HyperFrames skill，120 个镜头配方，复刻苹果等发布片的镜头并出 MP4 | 🀄 |
| **B** | 56 | [iart-ai/tiktok-video-skills](https://github.com/iart-ai/tiktok-video-skills) [样片](https://github.com/iart-ai/tiktok-video-skills/blob/HEAD/showcase.gif) | 51 | 2026-06 |  | Reels/TikTok 短视频技能集：钩子节奏、逐字字幕、倒计时、字幕条 | 📱 |
| **B** | 56 | [risingjerry/motion-skill](https://github.com/risingjerry/motion-skill) [样片](https://github.com/risingjerry/motion-skill/blob/HEAD/docs/demo.gif) | 2 | 2026-11 | [847](https://www.bilibili.com/video/BV1n3s16fEkM) | 分镜确认后用代码渲染 4K 动效视频：产品发布、应用宣传、Logo 动画 | 🆕🀄 |

### 全自动短视频 · One-click shorts

| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |
|:-:|--:|---|--:|---|--:|---|---|
| **S** | 86 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) [样片](https://www.youtube.com/@OpenMontage) | 87.5k | 2026-03 | [9158](https://www.bilibili.com/video/BV1TYKZ6tEyZ) | agent 驱动的完整视频制作系统，含分镜审批、生成素材与成片合成<br><sub>👀 电影感强，画面依赖生成模型素材</sub> | 📱🀄🧪👀 |
| **A** | 75 | [fahniazz/claude-shorts-skills](https://github.com/fahniazz/claude-shorts-skills) [样片](https://www.youtube.com/shorts/ZavYvrUcA8Q) | 697 | 2026-11 |  | Claude Code 技能：做 3D 卡通故事竖屏 Shorts、Minecraft 故事片与同步字幕<br><sub>👀 竖屏 3D 卡通故事，完成度中上</sub> | 🆕📱👀 |
| **A** | 75 | [qualixar/brief2mp4](https://github.com/qualixar/brief2mp4) [样片](https://youtu.be/aP2wHwG_dSA) | 123 | 2026-11 | [64](https://www.bilibili.com/video/BV1KayhzZETH) | 写一份 brief 出成片 MP4：动效、讲解、纪录片、Shorts、3D 动画 | 🆕🧠📱 |
| **A** | 73 | [CryptoYuyyy02/stickman-video-director](https://github.com/CryptoYuyyy02/stickman-video-director) [样片](https://github.com/CryptoYuyyy02/stickman-video-director/blob/HEAD/demo/icarus-b8.mp4) | 270 | 2026-11 | [400](https://www.bilibili.com/video/BV11gyXzHEAn) | 给 Muse 用的火柴人故事短片技能：分场生成、中文配音、配乐、字幕、ffmpeg 拼接 | 🆕🀄 |
| **A** | 71 | [FireRedTeam/FireRed-OpenStoryline](https://github.com/FireRedTeam/FireRed-OpenStoryline) [样片](https://fireredteam-firered-openstoryline.hf.space/) | 3.8k | 2026-02 | [8175](https://www.bilibili.com/video/BV1fkAqzFEzH) | 用对话驱动的视频创作 agent，从素材到成片的故事线流水线 | 🀄 |
| **A** | 70 | [anneheartrecord/charles-video-maker](https://github.com/anneheartrecord/charles-video-maker) [样片](https://www.douyin.com/video/7700211164583873834) | 105 | 2026-10 |  | 文字稿出带配音字幕封面的竖版知识短视频，画面代码逐帧绘制 | 🆕🧠📱🀄 |
| **B** | 68 | [lumtekvn/lumreels](https://github.com/lumtekvn/lumreels) [样片](https://github.com/lumtekvn/lumreels/blob/main/docs/img/readme/demo.webp) | 795 | 2026-11 |  | 文字生成 1080x1920 竖屏视频，160 多种风格由 AI 现写 HTML/WebGL 场景 | 🆕📱💰 |
| **B** | 67 | [ATH-MaaS/Pixelle-Video](https://github.com/ATH-MaaS/Pixelle-Video) [样片](https://www.bilibili.com/video/BV1WzyGBnEVp/) | 30.9k | 2025-11 | [1.0 万](https://www.bilibili.com/video/BV1iS9eBxEs3) | 输入主题自动写文案、配图或视频、配音、加配乐并合成短视频 | 📱🀄 |
| **B** | 67 | [HeyChengC/bighead-collage](https://github.com/HeyChengC/bighead-collage) [样片](https://github.com/HeyChengC/bighead-collage/blob/HEAD/anchors/demo_hardcases01_30s.gif) | 101 | 2026-10 |  | 给选题和文案出9:16大头拼贴人物故事短片，含配音音效和十项自查 | 🆕📱🀄 |
| **B** | 66 | [Alisa0808/vox-director](https://github.com/Alisa0808/vox-director) [样片](https://github.com/user-attachments/assets/ed08d230-7bcb-4b48-a17d-23c079208f9f) | 3.6k | 2026-07 | [497](https://www.bilibili.com/video/BV1az3H6LEUA) | 一个主题自动生成 Vox 风格纸拼贴讲解/广告片，含配音配乐字幕 | 📱💰 |
| **B** | 66 | [talsiach/take-one](https://github.com/talsiach/take-one) [样片](https://github.com/user-attachments/assets/f2e005dc-b6b0-4023-b3d7-9bd958643022) | 554 | 2026-10 |  | 一句话出发布片、广告或 MV：定创意写脚本、做画面配音乐剪辑，再审看修改 | 🆕 |
| **B** | 65 | [BetaVersionHQ/beta-version-blox-studio](https://github.com/BetaVersionHQ/beta-version-blox-studio) [样片](https://youtu.be/qy-y6BFmXV0) | 54 | 2026-11 |  | 一个想法或脚本生成 9:16 方块风 3D 动画短片 | 🆕📱 |
| **B** | 64 | [blotato/contentskills](https://github.com/blotato/contentskills) [样片](https://github.com/blotato/contentskills/blob/main/docs/readme/themes/modern.jpg) | 769 | 2026-11 |  | agent 写分镜、网页预览批注后出竖屏短视频，含多种主题风格 | 🆕📱 |
| **B** | 64 | [Finderchangchang/brewreel](https://github.com/Finderchangchang/brewreel) [样片](https://github.com/Finderchangchang/brewreel/releases/download/v0.9.0/brewreel-v0.9.0-talk-demo.mp4) | 201 | 2026-09 |  | 产品简报出竖版宣传片，另有口播配画面和讲课视频 | 🆕📱🀄 |
| **B** | 64 | [SyedBahjat/claude-stickman-shorts](https://github.com/SyedBahjat/claude-stickman-shorts) [样片](https://github.com/SyedBahjat/claude-stickman-shorts/blob/HEAD/examples/videos/lasttrain-p1.mp4) | 53 | 2026-11 |  | 火柴人互动故事短片，并可克隆任意视频格式，竖屏出 Shorts/Reels | 🆕📱 |
| **B** | 63 | [BetaVersionHQ/beta-version-toon-studio](https://github.com/BetaVersionHQ/beta-version-toon-studio) [样片](https://youtu.be/ogDCe4KX-Ag) | 101 | 2026-11 |  | 想法或脚本生成9:16三维卡通短片，Claude Code 加 Blender | 🆕📱 |
| **B** | 62 | [ersinkoc/AI-Video-Factory](https://github.com/ersinkoc/AI-Video-Factory) [样片](https://github.com/ersinkoc/AI-Video-Factory/blob/main/docs/assets/ai-video-factory-0.6.0-styles.png) | 866 | 2026-10 |  | 一个主题生成带旁白的动画 YouTube 视频，也可出竖屏 Shorts 与 MG 片 | 🆕📱 |
| **B** | 62 | [luispablovillasenor-afk/shorts-animados-claude](https://github.com/luispablovillasenor-afk/shorts-animados-claude) [样片](https://github.com/luispablovillasenor-afk/shorts-animados-claude/blob/HEAD/ejemplos/video-alejandro-caricatura.mp4) | 103 | 2026-11 |  | 西语 skill：2D角色加3D世界的竖屏故事短片，或Blender写实3D | 🆕📱 |
| **B** | 61 | [openstory-so/openstory](https://github.com/openstory-so/openstory) [样片](https://assets.openstory.so/styles/action/canonical.mp4) | 732 | 2025-08 | [5650](https://www.bilibili.com/video/BV1rFDLBKEsT) | 贴入剧本生成角色一致、带配音配乐的多镜头短片 | 💰 |
| **B** | 61 | [trustfuture/simon-skills](https://github.com/trustfuture/simon-skills) [样片](https://github.com/trustfuture/simon-skills/releases/download/readme-assets-v1/inv-hook.gif) | 592 | 2026-09 |  | 一句选题出片的不露脸视频 skill：调查长片与手绘白板讲解 | 🀄 |
| **B** | 61 | [huytranvan2010/AI-auto-generate-video](https://github.com/huytranvan2010/AI-auto-generate-video) [样片](https://youtube.com/shorts/LUAgRhPBONg) | 518 | 2026-06 |  | 越南语文章或链接一条命令生成 1080x1920 竖屏短视频，含配音与音效 | 📱 |
| **B** | 61 | [10291124jcjc-dotcom/ancient-rap-battle](https://github.com/10291124jcjc-dotcom/ancient-rap-battle) [样片](https://github.com/user-attachments/assets/9c620e92-4e5d-4da9-93ff-3ef39cfedbe6) | 265 | 2026-10 |  | 一句话做古人说唱对决短视频：写词、做歌、即梦生成画面、对口型、剪辑字幕 | 🆕🀄💰 |
| **B** | 61 | [useapi/muse-api](https://github.com/useapi/muse-api) [样片](https://www.youtube.com/watch?v=OMUGbfRIO5E) | 96 | 2026-10 |  | Meta Muse 接口示例：图生视频、30秒竖屏配音短片 | 🆕📱🀄💰 |
| **B** | 60 | [SerenaMugua/news-documentary-video-skill](https://github.com/SerenaMugua/news-documentary-video-skill) [样片](https://github.com/user-attachments/assets/661547f4-ab29-413f-9653-6432000c270a) | 104 | 2026-11 |  | 给新闻选题自动调研并代码渲染新闻纪实风 1080p 视频 | 🆕🀄⚠️ |
| **B** | 60 | [autoip/dreamfab](https://github.com/autoip/dreamfab) [样片](https://youtu.be/kA4J9kLOVVo) | 55 | 2026-10 |  | AI agent 影音产线：短剧、MV、解说、广告、新闻，自动写本到上架 YouTube | 🆕📱🀄💰 |
| **B** | 60 | [liangdabiao/story-handdrawn-remotion](https://github.com/liangdabiao/story-handdrawn-remotion) [样片](https://www.bilibili.com/video/BV1a23Z6jEkn/) | 41 | 2026-08 | [216](https://www.bilibili.com/video/BV1PoM26FErf) | 故事文本转手绘日记漫画风竖屏视频，文字到黑白到彩色三段擦除 | 📱🀄 |
| **B** | 59 | [HKUDS/ViMax](https://github.com/HKUDS/ViMax) [样片](https://github.com/user-attachments/assets/5bad46b2-8276-4e1d-9480-3522640744b2) | 13.4k | 2025-03 | [1.6 万](https://www.bilibili.com/video/BV1QrjR6DEfd) | 从创意、剧本或小说生成多镜头视频，带分镜和角色一致性<br><sub>👀 视频生成模型出片，电影感强，不是代码渲染</sub> | 🀄💰👀 |
| **B** | 59 | [sonlovinbot-team/Muse-animated-short-film](https://github.com/sonlovinbot-team/Muse-animated-short-film) [样片](https://youtu.be/kysOeBo5Qtw) | 322 | 2026-10 |  | 在 Muse AI 上从创意到成片的 2D 动画短片流程：角色、分镜、视频、旁白、ffmpeg 合成 | 🆕📱💰 |
| **B** | 59 | [LordVayron/video-factory](https://github.com/LordVayron/video-factory) [样片](https://videofactory-tv.vercel.app) | 81 | 2026-10 |  | agent 写本、调 Seedance 出片：UGC 广告、微短剧、情景喜剧、冥想长片 | 🆕📱💰 |
| **B** | 59 | [liangdabiao/story-handdrawn-video](https://github.com/liangdabiao/story-handdrawn-video) [样片](https://www.bilibili.com/video/BV1PDuj61EWs/) | 58 | 2026-08 | [42](https://www.bilibili.com/video/BV1HV8y6TEsd) | 中英文故事变 9:16 竖屏蜡笔手绘短视频，Agnes 文生视频加 edge-tts | 📱🀄 |
| **B** | 58 | [thuann-vn/claude-3d-animated-shorts](https://github.com/thuann-vn/claude-3d-animated-shorts) [样片](https://github.com/thuann-vn/claude-3d-animated-shorts/blob/HEAD/references/images/office-set.png) | 166 | 2026-11 |  | 竖屏3D角色故事短片，three.js逐帧渲染 | 🆕📱 |
| **B** | 57 | [WinkLore/cartoon-shorts-kit](https://github.com/WinkLore/cartoon-shorts-kit) [样片](https://github.com/WinkLore/cartoon-shorts-kit/blob/HEAD/docs/example_still.jpg) | 55 | 2026-12 |  | 竖屏动画故事短片：扁平 2D 角色置于手绘 3D 场景 | 🆕📱 |

### 作品源码 · Source of a finished film

| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |
|:-:|--:|---|--:|---|--:|---|---|
| **A** | 84 | [Nyankomintsu/world-execute-me-lyric-mv](https://github.com/Nyankomintsu/world-execute-me-lyric-mv) [样片](https://www.bilibili.com/video/BV186pc65E68) | 660 | 2026-10 | [121.2 万](https://www.bilibili.com/video/BV186pc65E68) | 用代码逐帧渲染的《world.execute(me);》同人歌词 MV，讲成与 Claude 的聊天 | 🆕🀄 |
| **A** | 81 | [mexicat/pdoom-video](https://github.com/mexicat/pdoom-video) [样片](https://www.youtube.com/watch?v=5EoO5413dBY) | 4.1k | 2026-09 | [2.3 万](https://www.bilibili.com/video/BV1CQaV6oEAe) | 由 Claude 写代码渲染的歌词卡拉 OK 音乐视频，帧由歌曲时间决定 | 🆕🧠 |
| **A** | 77 | [JohnHeibel/PDoomVideo](https://github.com/JohnHeibel/PDoomVideo) [样片](https://youtu.be/8j-hR4fJywU) | 3.1k | 2026-09 | [1010](https://www.bilibili.com/video/BV1DHhd6WEPP) | Claude Opus 5.5 做的 P(doom) 歌曲音乐视频的完整源码<br><sub>👀 卡通方块角色可爱但简单</sub> | 🆕🧠👀 |
| **B** | 67 | [zahT3/china](https://github.com/zahT3/china) [样片](https://github.com/user-attachments/assets/fd29a0ce-001c-4222-89ee-8253418c479a) | 527 | 2026-12 |  | 百万播放宣传片《China》的代码、提示词与工作流，Claude Code 制作 | 🆕🧠🀄💰 |
| **B** | 66 | [MisakaZentai/world-execute-me-dsh-pv](https://github.com/MisakaZentai/world-execute-me-dsh-pv) [样片](https://www.bilibili.com/video/BV1xCai6aE9g/) | 739 | 2026-09 |  | 代码逐帧渲染的 TUI 风格同人 PV《world.execute(me);》 | 🆕🀄 |
| **B** | 62 | [sevenevesai/riso-windowseat](https://github.com/sevenevesai/riso-windowseat) [样片](https://seveneves.ai/riso/) | 330 | 2026-09 |  | 单个 index.html 用 Canvas 2D 与 Web Audio 程序化绘制的孔版印刷风短片，附配套技能与渲染工具 | 🆕 |
| **B** | 62 | [ledbetterljoshua/functional-emotions-video](https://github.com/ledbetterljoshua/functional-emotions-video) [样片](https://x.com/eudaemonea/status/2102610626321490404) | 84 | 2026-09 |  | Claude 写的手绘笔触风 MV，自制 WebGL2 笔触渲染器，歌曲 Suno 生成 | 🆕🧠 |

### 渲染框架 · Engines & toolkits

| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |
|:-:|--:|---|--:|---|--:|---|---|
| **A** | 86 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) [样片](https://static.heygen.ai/hyperframes-oss/homepage/showcase/hq/website-to-launch-v1.mp4) | 102.4k | 2026-03 | [2.1 万](https://www.bilibili.com/video/BV1g4xm6nEfh) | 用 HTML 写视频、由 agent 驱动渲染的产品发布片、解说片和 YouTube 单集<br><sub>👀 官方发布片精致；但 B 站用户多说成片像 PPT、要反复抽卡，一条同题对比里比 Remotion 慢且贵</sub> | 🧪👀 |
| **A** | 73 | [dmtrKovalenko/fframes](https://github.com/dmtrKovalenko/fframes) [样片](https://github.com/user-attachments/assets/9fdfd7b6-121b-4b49-bbf4-6f34d240f3a5) | 7.1k | 2021-11 |  | 用 Rust 把每一帧写成 SVG 树来渲染视频，配 agent 技能快速迭代<br><sub>👀 样片有艺术感，转场流畅</sub> | 📱👀 |
| **A** | 73 | [staryone/motlab](https://github.com/staryone/motlab) [样片](https://github.com/user-attachments/assets/5e2ff219-697c-459f-a273-f36cb11db1d1) | 786 | 2026-11 |  | 场景即 canvas 代码的视频引擎，agent 按参考写场景，无头 Chrome 渲染到 4K<br><sub>👀 样片是产品演示，不是成片</sub> | 🆕📱👀 |
| **A** | 71 | [shinyobjectz/raea](https://github.com/shinyobjectz/raea) [样片](https://media.raea.io/#goose-learns-raea) | 6.3k | 2026-10 |  | 用 React 和 TypeScript 写视频、动效、3D 与游戏，在本机 GPU 渲染 | 🆕 |
| **A** | 70 | [voyager-so/vork](https://github.com/voyager-so/vork) [样片](https://github.com/user-attachments/assets/03cfa020-be40-483a-89af-1ef77467b7a0) | 2.6k | 2026-11 |  | 给 AI agent 用的 3D、特效、动效图形渲染引擎，代码出片 | 🆕 |
| **B** | 67 | [0xS4N4TG/kinetograph](https://github.com/0xS4N4TG/kinetograph) [样片](https://github.com/0xS4N4TG/kinetograph/blob/main/docs/readme/hero.webp) | 580 | 2026-10 |  | 无浏览器的程序化视频引擎：TS 或 HTML 写视频，Rust GPU 合成逐帧渲染 | 🆕 |
| **B** | 66 | [shadcn-labs/snapcn](https://github.com/shadcn-labs/snapcn) [样片](https://media.snapcn.dev/site/hero.gif) | 799 | 2026-07 |  | 面向产品演示视频的 Remotion 组件库，含终端、设备框、文字出现等 21 个组件 |  |
| **B** | 66 | [HoldMyBeer-gg/blenderwright](https://github.com/HoldMyBeer-gg/blenderwright) [样片](https://raw.githubusercontent.com/HoldMyBeer-gg/blenderwright/main/shuttle-launch.gif) | 254 | 2026-03 |  | Blender 的 MCP 服务器，279 个工具，让 Claude 建模、打光、做关键帧动画并渲染 | 🧠 |
| **B** | 65 | [ZLHad/OpenVideoHarness](https://github.com/ZLHad/OpenVideoHarness) [样片](https://zlhad.top/OpenVideoHarness/docs/site/?lang=en#studio) | 57 | 2026-09 |  | 一句话让 agent 写代码出片，12 种片型、43 种风格、5 个引擎，带 Studio 复审窗口 | 🆕📱🀄 |
| **B** | 64 | [PansaLegrand/dojo-video-engine](https://github.com/PansaLegrand/dojo-video-engine) [样片](https://github.com/PansaLegrand/dojo-video-engine/blob/HEAD/docs/assets/showcase/amd-earnings/AMD-Q3-2026.mp4) | 112 | 2026-06 |  | TypeScript+JSON 的浏览器端视频引擎：场景编排、预览、导出MP4 | 📱 |
| **B** | 64 | [francozanardi/papermotion](https://github.com/francozanardi/papermotion) [样片](https://github.com/user-attachments/assets/4e585b3d-4214-43ab-9fe0-a7b1aab6b924) | 50 | 2026-09 |  | 给 AI agent 用的纸雕动画引擎，全代码生成画面与声音，无需素材 | 🆕🧠 |
| **B** | 62 | [subroy13/handanim](https://github.com/subroy13/handanim) [样片](https://github.com/subroy13/handanim/raw/master/docs/source/_static/gallery/hero_showcase.gif) | 63 | 2025-04 |  | Python 手绘白板动画库，带 TTS 旁白、粉笔音效、MCP 服务器 | 📱 |
| **B** | 60 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 79.4k | 2020-06 |  | 用 React 写视频，可由 agent 驱动或批量渲染 |  |
| **B** | 58 | [midrender/revideo](https://github.com/midrender/revideo) [样片](https://github.com/midrender/revideo/blob/HEAD/packages/template/scramble.gif) | 4.3k | 2024-03 |  | 用 TypeScript 描述场景并渲染成视频的引擎，含无头渲染 API |  |
| **B** | 56 | [remotion-dev/skills](https://github.com/remotion-dev/skills) | 9.3k | 2026-01 |  | Remotion 官方 agent 技能包，让 agent 写出规范的 Remotion 视频 | 🧪 |
| **B** | 56 | [STARDUSTLC666/dsh-remotion](https://github.com/STARDUSTLC666/dsh-remotion) [样片](https://raw.githubusercontent.com/STARDUSTLC666/dsh-remotion/master/docs/assets/intro/screen-zh.webp) | 51 | 2026-08 |  | DeepSeek Harness 里用 React/Remotion 做视频，Studio 预览，本机渲染 MP4 | 📱🀄 |

### 合集 · Collections

| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |
|:-:|--:|---|--:|---|--:|---|---|
| **B** | 68 | [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) [样片](https://skillry.dev/ai-videos/opus-5-5) | 17.8k | 2026-09 |  | 用 Claude Opus 5.5 写代码做出的爆款动画视频及其提示词合集 | 🆕🧠 |
| **B** | 64 | [Pluviobyte/video-production-skills](https://github.com/Pluviobyte/video-production-skills) [样片](https://github.com/Pluviobyte/video-production-skills) | 735 | 2026-06 |  | AI 视频制作 skill 库：动效导演、参考视频复刻质检、片头包装 | 🀄 |
| **B** | 64 | [opusvideo/awesome-claude-video](https://github.com/opusvideo/awesome-claude-video) [样片](https://github.com/user-attachments/assets/0005d4cf-acdd-42aa-af16-dbebe167126d) | 260 | 2026-09 |  | 用 Claude Opus 5.5 做的动画与视频作品合集，附原帖、提示词和实现指南 | 🆕🧠🀄 |
| **B** | 64 | [LeaddeOpenLab/awesome-opus-5-5-video-prompts](https://github.com/LeaddeOpenLab/awesome-opus-5-5-video-prompts) [样片](https://github.com/LeaddeOpenLab/awesome-opus-5-5-video-prompts/blob/HEAD/data/gifs/2103449416325890146.gif) | 207 | 2026-09 |  | Opus 5.5 做动效、讲解、3D 视频的提示词合集，带预览 | 🆕🧠🀄 |
| **B** | 63 | [athemeroy/awesome-claude-5-5-videos](https://github.com/athemeroy/awesome-claude-5-5-videos) | 1.1k | 2026-09 |  | 用 Claude 写代码做视频的 597 条来源帖、作品与已公开提示词合集 | 🆕🧠🀄 |
| **B** | 61 | [Anil-matcha/awesome-generative-ai-apps](https://github.com/Anil-matcha/awesome-generative-ai-apps) [样片](https://www.youtube.com/watch?v=X_kbyQyhgmI) | 897 | 2024-01 |  | 50 个可自部署的 AI SaaS 模板合集，含视频生成与竖屏短视频应用 | 🧠💰 |
| **B** | 60 | [zhenbai123/GPT-code-video-skills](https://github.com/zhenbai123/GPT-code-video-skills) | 539 | 2026-12 |  | 收录 662 个开源 AI 纯代码视频技能的十大分类手册，附逆向拆解脚本 | 🆕📱🀄 |
| **B** | 59 | [mailes/awesome-claude-5-5-videos](https://github.com/mailes/awesome-claude-5-5-videos) [样片](https://workskill.tools/ai-videos/opus-5-5) | 20 | 2026-10 |  | 587 个 Claude Opus 5.5 与 Fable 5.5 爆款视频及提示词的画廊 | 🆕🧠🀄 |
| **B** | 59 | [Fangx-AI/fx-promo](https://github.com/Fangx-AI/fx-promo) [样片](https://fangx-ai.github.io/fx-promo/) | 2 | 2026-12 | [37](https://www.bilibili.com/video/BV1SwC2zzE1M) | GPT-6.3 Astra 宣传片作品榜，12 个行业，可复制制作指令 | 🆕📱🀄 |
| **B** | 58 | [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) [样片](https://agentskillshub.top/best/claude-video-skills/) | 3.8k | 2026-09 |  | 让 Claude Code 等 agent 做视频的开源技能与工具合集，678 个仓库 | 🆕🧠🀄 |

### 其他 · Other

| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |
|:-:|--:|---|--:|---|--:|---|---|
| **A** | 81 | [tt-a1i/archify](https://github.com/tt-a1i/archify) [样片](https://archify.si/gallery) | 109.9k | 2026-04 | [5.6 万](https://www.bilibili.com/video/BV1H6tA6DE13) | 让 agent 把想法生成可交互 HTML 图示，并可导出 1080p 讲解视频 | 🀄 |
| **A** | 77 | [HaD0Yun/CozyClay](https://github.com/HaD0Yun/CozyClay) [样片](https://cozyclay.org) | 1.8k | 2026-07 | [3770](https://www.bilibili.com/video/BV1McHK6pE4Q) | 浏览器里搭 3D 分镜预演，导出参考让视频模型照着生成成片<br><sub>👀 3D 预演导出给视频模型，样片偏暗</sub> | 🀄👀 |
| **A** | 71 | [win4r/video-director](https://github.com/win4r/video-director) [样片](https://github.com/win4r/video-director/blob/main/assets/demo.mp4) | 605 | 2026-10 |  | Claude 技能：用 HTML/Canvas/Three.js 代码导演、构建并验证短视频 | 🆕🧠🀄 |
| **A** | 70 | [ThinkFlowLab/OpenDirector](https://github.com/ThinkFlowLab/OpenDirector) [样片](https://github.com/ThinkFlowLab/OpenDirector/blob/main/docs/guides/assets/dota2-short-film.mp4?raw=true) | 866 | 2026-10 |  | 本地优先的 AI 视频工作台：agent 生成素材、时间线剪辑、导出 MP4 | 🆕🀄 |
| **A** | 70 | [ChrisHKAI/ChrisHKAI-Video](https://github.com/ChrisHKAI/ChrisHKAI-Video) [样片](https://github.com/ChrisHKAI/ChrisHKAI-Video/releases/download/films/isnail-intro.mp4) | 177 | 2026-10 |  | 粘贴X链接，生成以博主为主角的3D乙烯玩具短片 | 🆕🧠🀄 |
| **B** | 68 | [zakariaf/cinecode](https://github.com/zakariaf/cinecode) [样片](https://zakaria.dev/cinecode/) | 45 | 2026-11 | [204](https://www.bilibili.com/video/BV1EVyWzoE6d) | JSON 分镜转完整动画片，场景、角色、配乐全由代码生成 | 🆕 |
| **B** | 65 | [gnawbit/tabretake](https://github.com/gnawbit/tabretake) [样片](https://github.com/gnawbit/tabretake/blob/HEAD/docs/examples/2048/comparison.gif) | 92 | 2026-11 |  | 录一次网页操作，生成README GIF 和9:16演示视频，UI变了可重放<br><sub>👀 样片是网页录屏，不算成片</sub> | 🆕📱🀄👀 |
| **B** | 64 | [michaelrubloff/splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough) [样片](https://github.com/michaelrubloff/splat-walkthrough/blob/HEAD/media/walk-street.gif) | 165 | 2026-12 |  | 把高斯点云扫描做成手持漫游视频 | 🆕 |
| **B** | 63 | [fantuan-lab/animated-sticker-studio](https://github.com/fantuan-lab/animated-sticker-studio) [样片](https://github.com/fantuan-lab/animated-sticker-studio/raw/main/examples/onigiri-cat/hero.webp) | 78 | 2026-11 |  | 一张角色图生成整套动态聊天表情，按微信、Telegram、LINE 等规格导出 | 🆕🀄 |
| **B** | 62 | [Lanqiao-Luca/ai-video-marker](https://github.com/Lanqiao-Luca/ai-video-marker) [样片](https://github.com/Lanqiao-Luca/ai-video-marker/blob/main/assets/videos/reference-comic/preview.mp4) | 686 | 2026-10 |  | AI 视频创作工作流：Python 像素动画示例、AI 漫画短片与分镜配乐方法<br><sub>👀 样片是生图动画，偏方法说明而不是工具</sub> | 🆕📱🀄👀 |
| **B** | 62 | [Avijit07x/cursorcam](https://github.com/Avijit07x/cursorcam) [样片](https://github.com/Avijit07x/cursorcam/blob/HEAD/assets/demo.mp4) | 106 | 2026-10 |  | 让 agent 点击网页应用并录出带点击放大的1080p 60fps演示MP4 | 🆕 |
| **B** | 62 | [yoruuuchan/create-blender-story-video](https://github.com/yoruuuchan/create-blender-story-video) [样片](https://github.com/yoruuuchan/create-blender-story-video/blob/HEAD/docs/media/poolcore.gif) | 97 | 2026-07 |  | Blender 3D故事片流水线：分镜、渲染、剪辑、4K质检 | 📱🀄 |
| **B** | 61 | [veedstudio/open-edit](https://github.com/veedstudio/open-edit) [样片](https://github.com/veedstudio/open-edit/releases/download/launch-examples/openedit-astra.mp4) | 1.9k | 2026-07 |  | agent 驱动的剪辑流水线：加字幕、动效、幻灯并渲染 MP4 |  |
| **B** | 61 | [remi-kailli/blender-procedural-animation-skill](https://github.com/remi-kailli/blender-procedural-animation-skill) [样片](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/HEAD/media/octet_final.mp4) | 163 | 2026-12 |  | agent用Blender脚本导演并渲染短3D片 | 🆕 |
| **B** | 58 | [whystrohm/shotkit](https://github.com/whystrohm/shotkit) [样片](https://whystrohm.com/shotkit) | 103 | 2026-05 |  | 逐镜头规划与审片：分镜、品牌、帧生成与粗剪，Remotion 渲染多比例 | 📱🀄 |
<!-- LIST:END -->

### 相关合集

我们合并过的同类合集，各有侧重：

| 合集 | 侧重 |
|---|---|
| [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | 收录最多，有安全评级和端到端实测 |
| [AaronAust1n/awesome-video-skills](https://github.com/AaronAust1n/awesome-video-skills) | 视频技能 |
| [ella-wang-opus/awesome-video-skills](https://github.com/ella-wang-opus/awesome-video-skills) | 视频技能 |
| [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | Opus 5.5 做的爆款视频加提示词 |
| [athemeroy/awesome-claude-5-5-videos](https://github.com/athemeroy/awesome-claude-5-5-videos) | Opus 5.5 做的爆款视频加提示词 |
| [zhaotoday/awesome-ai-video](https://github.com/zhaotoday/awesome-ai-video) | 中文 AI 视频产线，偏短剧和模型 |
| [cclank/lanshu-awesome-ai-video-kit](https://github.com/cclank/lanshu-awesome-ai-video-kit) | 企业 AI 视频工具包 |
| [Markjinli/awesome-hyperframes-prompt](https://github.com/Markjinli/awesome-hyperframes-prompt)、[tavily-api/awesome-hyperframes](https://github.com/tavily-api/awesome-hyperframes) | HyperFrames |
| [rohitg00/awesome-claude-design](https://github.com/rohitg00/awesome-claude-design) | 设计和动效提示词 |

### 怎么更新

```bash
# 1. 重新搜集并查元数据
python3 scripts/bili_github.py data/bili "关键词1" "关键词2"
python3 scripts/gh_repo_meta.py links <合集README>... > data/slugs.txt
python3 scripts/gh_repo_meta.py meta data/slugs.txt data/candidates.tsv
# 2. 按 docs/fact-schema.md 把每个仓库的事实写进 data/facts/*.jsonl
# 3. 打分并重建上面的列表
python3 scripts/score.py
```

欢迎提 issue 或 PR，补漏收的仓库、纠正写错的事实。

## English

A scored list of open-source repos that let AI coding agents (Claude Code, Codex and others) **make videos in code**. It covers explainers, viral-video remakes, music videos, motion graphics, one-click shorts, source code of finished films, and engines.

What is different here:

- **Every repo is scored and graded, favouring the new generation.** Opus 5.5 (released 2026-09-22) split this field into two eras, so the score weighs most: when the repo was made and whether it is built for Opus 5.5-class agents, how fast it gains stars, and Bilibili plays of videos about it. Then:
  - evidence: GitHub stars, Bilibili plays, third-party test
  - what the README shows of the finished film
  - whether it runs free, installs in one line, and is maintained

  For the top 49 repos we looked at 12-frame contact sheets of the samples and read GitHub issues, Bilibili comments and third-party reviews before finalising the grade (marked 👀). The score shows evidence and red flags; it does not show which tool makes the best film from the same brief — nobody, us included, has run that test for the niche explainer tools. See [docs/rubric.md](docs/rubric.md).
- **Sources go beyond GitHub.** We merged 11 similar lists and pulled the GitHub links from the descriptions of 758 Bilibili videos, where many Chinese tutorials and viral films publish their repos.
- **Flags for what actually stops you:** Chinese text, vertical 9:16, commercial use, required payment.

Data as of 2026-12-14. Rerun the scripts in `scripts/` to refresh.

## License

The list text and data are [CC0](LICENSE). Each linked repo keeps its own license; check it before use.
