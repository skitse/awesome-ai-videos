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

**每个仓库都有评分和等级。** 分数由三部分组成，按公开的标准用脚本算出来：

- 热度证据：GitHub 星数、B 站视频的播放量、第三方实测
- README 里展示的成片
- 能不能免费跑、好不好装、还有没有人维护

头部的 49 个仓库，我们看了样片的抽帧（每条 12 帧），并读了 GitHub issue、B 站测评视频的评论和第三方测评文章，再加减分，标 👀。评分标准见 [docs/rubric.md](docs/rubric.md)，评价原始材料见 [data/reviews/](data/reviews/)。

**这份评分能说明什么、不能说明什么：**

能说明：
- 哪些仓库证据多
- 哪些仓库作者展示的样片好看
- 哪些仓库要付费、不支持竖屏或中文、不能商用
- 哪些仓库有用户报告过坑

不能说明：
- 拿同一个题目给它们，谁做得最好。我们没有逐个安装运行，抽帧也看不出节奏和声音。
- 垂直类工具，比如 Vibe 知识大赏系、手绘讲解类，几乎没有第三方测评。

要选工具，最可靠的办法仍然是拿同一个题目，把候选的几个都跑一遍。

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
共收录 **433** 个仓库：S 级 14 个，A 级 130 个，B 级 149 个，C 级 140 个。下面每类列出 S、A、B 级；C 级和全部字段见 [`data/repos.csv`](data/repos.csv)。

**433** repos: 14 S, 130 A, 149 B, 140 C. Each section lists S, A and B; every repo and field is in `data/repos.csv`.

图例：📱 支持竖屏 · 🀄 支持中文 · 💰 必须付费 · ⚠️ 不可商用 · 🧪 通过第三方实测 · 📺 有 B 站视频介绍 · 👀 看过样片抽帧，部分参考了用户评价


### 知识讲解 · Explainers

| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |
|:-:|--:|---|--:|---|---|
| **A** | 87 | [vincentsch/explainroo](https://github.com/vincentsch/explainroo) [样片](https://github.com/user-attachments/assets/6dd5dc32-c975-4e0e-8cd4-2ef3ccc11e61) | 1.6k | Agent 写稿与 scenes.js，本地 Kokoro 配音、逐词定时，渲出讲解视频<br><sub>👀 画面干净但偏简单；横评里出片最快</sub> | 📱🀄🧪👀 |
| **S** | 87 | [HeyChengC/wallstreet-explainer](https://github.com/HeyChengC/wallstreet-explainer) [样片](https://github.com/HeyChengC/wallstreet-explainer/blob/HEAD/examples/nvda-vertical/sample.gif) | 1.6k | 财经科技解读短片：真人口播或无人出镜，自动配新闻截图、实拍与图表<br><sub>👀 中文财经解读排版成熟；口播部分用数字人</sub> | 📱🀄👀 |
| **S** | 83 | [HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film) [样片](https://github.com/HeyChengC/vibe-knowledge-film/blob/HEAD/examples/fold_C.gif) | 2.0k | 抖音式 Vibe 知识大赏短片：夜曲、寓言两种画风，先出 30 秒样片再做全片<br><sub>👀 看过《鸽子的迷信》《折叠》两段：插画舞台演心理实验、深色连续缩放讲机制，中文排版讲究，完成度很高</sub> | 🀄👀 |
| **A** | 82 | [cclank/lanshu-create-ai-presenter-video](https://github.com/cclank/lanshu-create-ai-presenter-video) [样片](https://lanshuagent.com/media/2090436108115136643-yEcbdXq1vqOmVYK3.mp4) | 3.1k | 话题或脚本变讲解视频：数字人讲解员配同步字幕，或选风格化讲解<br><sub>👀 主打数字人讲解员，不是代码动画</sub> | 📱🀄👀 |
| **S** | 82 | [threerocks/sweety-handdraw-video](https://github.com/threerocks/sweety-handdraw-video) [样片](https://github.com/threerocks/sweety-handdraw-video/releases/download/v1.2/docs--media--snake-story.mp4) | 1.4k | 主题或文章做成逐笔描线、手写字幕、有配音的手绘口播讲解视频<br><sub>👀 中文手绘逐笔描线，画面成熟，适合心理和情绪类讲解</sub> | 🀄👀 |
| **A** | 80 | [geeklee/srt-whiteboard-animation](https://github.com/geeklee/srt-whiteboard-animation) [样片](https://github.com/geeklee/srt-whiteboard-animation/blob/HEAD/examples/scene-01-monkey-mountain-stream.gif) | 6.1k | 把 SRT 字幕做成暖米黄纸张底的流式笔迹白板手绘动画 MP4<br><sub>👀 中文白板手绘成熟；用户评价两极，有人说丝滑，有人说画得简陋</sub> | 🀄👀 |
| **A** | 80 | [andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge) [样片](https://github.com/andyhuo520/vibe-knowledge/releases/download/v1.0.0/style-flash-42s.mp4) | 1.2k | 一个知识点做成有旁白、每句有出处的 1080p60 知识短片，44 套风格<br><sub>👀 中文知识短片多风格，信息密度高</sub> | 🀄👀 |
| **A** | 80 | [0xS4N4TG/papercut-explainer](https://github.com/0xS4N4TG/papercut-explainer) [样片](https://github.com/0xS4N4TG/papercut-explainer/blob/HEAD/docs/img/hello-reel.gif) | 309 | 分层纸雕风竖屏讲解短片，9 个 skill 加 Remotion 组件库<br><sub>👀 竖屏剪纸风，角色、视差和字幕都做得精致</sub> | 📱👀 |
| **A** | 77 | [liangdabiao/whiteboard-teacher-video](https://github.com/liangdabiao/whiteboard-teacher-video) [样片](https://www.bilibili.com/video/BV1mpn96UE7B/) | 638 | 把讲解稿变成手绘逐笔绘出的白板讲解视频，五套风格，自动配音效 | 📱🀄 |
| **A** | 77 | [njrhts2kvv-star/FredTalk](https://github.com/njrhts2kvv-star/FredTalk) [样片](https://www.fred-fu.com/visual-library) | 587 | 把口播稿做成动态视频：可检索动效库 + Remotion 合成并审看关键帧 | 🀄 |
| **A** | 76 | [petergyang/video-explainer](https://github.com/petergyang/video-explainer) [样片](https://github.com/user-attachments/assets/bdcc1496-7e1d-4956-844c-dab2d64c10b5) | 851 | 任意主题或文档生成约 1 分钟讲解视频，含动效、插画、3D 三种风格 | 📱 |
| **A** | 76 | [OneMoh/html-explainer](https://github.com/OneMoh/html-explainer) [样片](https://github.com/user-attachments/assets/8007843c-088d-457c-8550-81ec912e0add) | 352 | 任意主题生成带配音、硬字幕、封面的讲解视频，画面为 HTML 逐帧渲染 | 🀄 |
| **A** | 76 | [iart-ai/explainer-video-skills](https://github.com/iart-ai/explainer-video-skills) [样片](https://github.com/iart-ai/explainer-video-skills/blob/HEAD/showcase.gif) | 238 | 30-90秒讲解、回顾、手绘白板与等距动画 | 📱 |
| **A** | 75 | [digitalsamba/agent-video-toolkit](https://github.com/digitalsamba/agent-video-toolkit) [样片](https://www.youtube.com/watch?v=3HjPatdeal4) | 3.0k | Agent 写稿、配音、配图、配乐并渲染的讲解/产品演示/发布说明视频<br><sub>👀 样片只有标题动画，看不出成片质量</sub> | 📱👀 |
| **A** | 75 | [EH-bitcoin/true-story-video](https://github.com/EH-bitcoin/true-story-video) [样片](https://github.com/EH-bitcoin/true-story-video/blob/HEAD/examples/logbook/film.mp4) | 180 | 把原始史料做成短纪录片，含可编辑包与本地审片 | 🀄 |
| **A** | 75 | [haiderfarooq3/paper-reel](https://github.com/haiderfarooq3/paper-reel) [样片](https://github.com/haiderfarooq3/paper-reel/blob/HEAD/docs/demo.mp4) | 168 | 一个主题生成剪纸风 9:16 讲解短片，词级字幕，全部本地 | 📱 |
| **A** | 75 | [wchhywizd/vibe-knowledge-interactive](https://github.com/wchhywizd/vibe-knowledge-interactive) [样片](https://github.com/wchhywizd/vibe-knowledge-interactive/blob/HEAD/assets/hook-birthday.gif) | 48 | Vibe 知识大赏风知识短片，互动式开场，带 100 条爆款数据与选题<br><sub>👀 中文互动式反常识开场，画面偏暗</sub> | 🀄👀 |
| **A** | 74 | [Cuongyd196/remotion-cuongit-template](https://github.com/Cuongyd196/remotion-cuongit-template) [样片](https://www.tiktok.com/@cuongit96/video/7680218859495804180) | 273 | 五个 Remotion 技能，做 9:16 科技短视频：话题讲解、GitHub 仓库介绍、A vs B 对比、纸艺 3D | 📱 |
| **A** | 74 | [vibe-motion/remotion-code-motion-explainer](https://github.com/vibe-motion/remotion-code-motion-explainer) [样片](https://github.com/vibe-motion/remotion-code-motion-explainer/blob/HEAD/assets/showcase/code-motion-promo-30s.mp4) | 51 | 脚本旁白转可编辑 Remotion 讲解动画，内置 63 个镜头库 | 📱🀄 |
| **A** | 73 | [ChenShuo2004/cs-board](https://github.com/ChenShuo2004/cs-board) [样片](https://github.com/ChenShuo2004/cs-board/blob/main/examples/scene-01-monkey-mountain-banana-whiteboard.gif) | 819 | 参考声音加中文文案自动生成白板手绘动画讲解视频 | 📱🀄💰 |
| **A** | 73 | [chuspeeism/dashi-animationstyle](https://github.com/chuspeeism/dashi-animationstyle) [样片](https://github.com/chuspeeism/dashi-animationstyle/blob/main/docs/7_手绘笔记.gif) | 518 | 把中文知识口播做成 7 种画风讲解动画，Claude 写 HTML/Canvas 逐帧画 | 🀄 |
| **A** | 73 | [lazypay/Archscribe](https://github.com/lazypay/Archscribe) [样片](https://github.com/lazypay/Archscribe/blob/HEAD/assets/previews/homepage-panorama.gif) | 400 | 由 JSON 生成手绘风动态架构图与流程图：Excalidraw 源文件、PNG 与会动的 GIF | 🀄 |
| **A** | 73 | [zeative/motion-educator](https://github.com/zeative/motion-educator) [样片](https://github.com/zeative/motion-educator/blob/HEAD/docs/media/demo.webp) | 156 | 可考证的拆解式科普片，先分镜后渲染1080p60 | 📱 |
| **A** | 73 | [SunandBean/paper2video](https://github.com/SunandBean/paper2video) [样片](https://github.com/SunandBean/paper2video/blob/HEAD/docs/demo.gif) | 65 | arXiv 论文转带配音、逐条核实的 1080p 讲解视频，另出竖版短片 | 📱 |
| **A** | 71 | [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) [样片](https://github.com/user-attachments/assets/e2771c68-a28c-4459-ac5a-a5b685181eeb) | 4.1k | 一个主题生成黑底动效图解讲解片，带配音、字幕、章节进度条 | 🀄⚠️ |
| **A** | 71 | [hi-nikola/hand-drawn-explainer-video-nikola](https://github.com/hi-nikola/hand-drawn-explainer-video-nikola) [样片](https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/main/examples/stroke-story/steve-jobs/steve-jobs-biography.mp4) | 539 | 主题或文稿做成讲一部分画一部分的中文手绘讲解视频，交付 MP4 与字幕 | 🀄 |
| **A** | 70 | [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) [样片](https://vincentwei1021.github.io/video-talkcraft/) | 2.8k | 口播稿加成品配音，字级对齐后渲出动效字卡解说成片<br><sub>👀 用户报告一次约 150 元的额度事故、线条过细；非商用许可</sub> | 📱🀄⚠️👀 |
| **A** | 70 | [showlab/Code2Video](https://github.com/showlab/Code2Video) [样片](https://github.com/user-attachments/assets/d906423f-734a-41c9-b102-b113ad3b3c25) | 2.5k | 用大模型生成 Manim 代码，自动做出教学讲解视频 | 🀄💰 |
| **A** | 70 | [sunxiayi/make-blender-education-video-skill](https://github.com/sunxiayi/make-blender-education-video-skill) [样片](https://github.com/user-attachments/assets/952a50de-8dce-4ac0-97fb-eaf98bd62518) | 89 | Blender 做的英文电影感科普视频（H100、心脏泵血等），含事实核查流程 | 🀄 |
| **A** | 70 | [showheyohtaki/motion-explainer](https://github.com/showheyohtaki/motion-explainer) [样片](https://github.com/showheyohtaki/motion-explainer/blob/HEAD/assets/preview.gif) | 84 | 为你的领域做「24 个名词」讲解动画：3 条循环视频加速查表 | 🀄 |
| **B** | 69 | [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) [样片](https://github.com/HarleyCoops/Math-To-Manim/blob/HEAD/docs/assets/rosenfeld-vizing-disproof/rosenfeld-vizing-disproof.mp4) | 3.2k | 把数学论文和定理转成 3D Manim 与 Blender 讲解短片 |  |
| **B** | 68 | [helblazer811/ManimML](https://github.com/helblazer811/ManimML) [样片](https://github.com/helblazer811/ManimML/blob/HEAD/assets/readme/convolutional_neural_network.gif) | 3.5k | 用 Manim 做神经网络等机器学习概念的动画可视化 |  |
| **B** | 68 | [jaxxchen003/book-video-factory](https://github.com/jaxxchen003/book-video-factory) | 114 | 中文书评短视频可审计流水线，含双语与纸拼贴风 | 📱🀄 |
| **B** | 68 | [Cuongyd196/whiteboard-video](https://github.com/Cuongyd196/whiteboard-video) [样片](https://github.com/Cuongyd196/whiteboard-video/raw/main/examples/cho-di-nhan-lai.gif) | 72 | 主题、剧本或 SRT 生成越南语白板手绘视频，手绘笔触跟随旁白 |  |
| **B** | 67 | [sitor-ai/frametell](https://github.com/sitor-ai/frametell) [样片](https://github.com/sitor-ai/frametell/blob/main/docs/media/sky-blue.mp4) | 577 | 一句话或资料生成会动页面的讲解视频，本地运行可接任意模型 | 🀄💰 |
| **B** | 67 | [Wing900/ManimCat](https://github.com/Wing900/ManimCat) [样片](https://github.com/user-attachments/assets/112975af-8e6e-4b3a-ab3c-761778ab7049) | 528 | 自然语言描述生成 Manim 数学动画，带 LaTeX 和代码自动纠错 | 🀄💰 |
| **B** | 67 | [Yusuke710/manim-skill](https://github.com/Yusuke710/manim-skill) [样片](https://github.com/Yusuke710/manim-skill/blob/HEAD/manim_skill.gif) | 241 | 3Blue1Brown风格讲解视频，带本地TTS旁白与字幕 |  |
| **B** | 67 | [Burntgogi/kar-plain](https://github.com/Burntgogi/kar-plain) [样片](https://github.com/Burntgogi/kar-plain/blob/HEAD/outputs/kar-plain.mp4) | 47 | 一个问题生成文章、图解、网页或 60 秒讲解视频 |  |
| **B** | 66 | [adithya-s-k/manim_skill](https://github.com/adithya-s-k/manim_skill) [样片](https://github.com/user-attachments/assets/3cd398b7-7cc6-43c1-a6e9-20077be6b009) | 1.4k | Manim 社区版与 ManimGL 的 skill，做 3Blue1Brown 式数学动画 |  |
| **B** | 66 | [sirioberati/YouTube-AI-Motion-Graphics](https://github.com/sirioberati/YouTube-AI-Motion-Graphics) [样片](https://github.com/sirioberati/YouTube-AI-Motion-Graphics/blob/HEAD/docs/gifs/D50Venn.gif) | 298 | 74 个 HTML 加 GSAP 的讲解动画板（图表、流程、对比），与配音逐词同步，Chrome 加 FFmpeg 导出 MP4 |  |
| **B** | 66 | [znyupup/knowledge-explainer-skill](https://github.com/znyupup/knowledge-explainer-skill) [样片](https://github.com/znyupup/knowledge-explainer-skill/raw/main/assets/showcases/double_pendulum.gif) | 81 | 分页 markdown 文稿一行命令生成讲解动画 mp4（双摆、折纸等物理演示） | 🀄 |
| **B** | 66 | [liangdabiao/math-concept-film](https://github.com/liangdabiao/math-concept-film) [样片](https://www.bilibili.com/video/BV1ws4R6fEHh/) | 40 | 说一个数学概念，得到带中文配音和字幕的 2 到 5 分钟 Manim 动画短片 | 🀄 |
| **B** | 64 | [GODGOD126/opus-5-5-86-styles-in-motion](https://github.com/GODGOD126/opus-5-5-86-styles-in-motion) | 134 | 选86种风格之一，先出20秒HTML样片再做讲解动画 | 🀄 |
| **B** | 63 | [graviton1221/Danim](https://github.com/graviton1221/Danim) [样片](https://github.com/graviton1221/Danim/blob/HEAD/image/DEMO1.gif) | 231 | 基于Manim的数据可视化动画(气泡图、分布图) |  |
| **B** | 63 | [haiderfarooq3/khan-explainer](https://github.com/haiderfarooq3/khan-explainer) [样片](https://github.com/haiderfarooq3/khan-explainer/blob/HEAD/docs/board.jpg) | 178 | 可汗学院风格板书手绘讲解，笔迹随语音同步 | 📱🀄 |
| **B** | 62 | [AmitSubhash/3brown1blue](https://github.com/AmitSubhash/3brown1blue) [样片](https://raw.githubusercontent.com/AmitSubhash/3brown1blue/main/assets/header.gif) | 71 | 从主题或幻灯生成 3Blue1Brown 风 Manim 讲解视频 |  |
| **B** | 61 | [Azure12355/weilanx-claude-videos](https://github.com/Azure12355/weilanx-claude-videos) | 314 | 全代码写成的手绘、像素风讲解视频，含 50 多期源码与 8 个工作流 skill | 🀄 |
| **B** | 61 | [AzenYes/leaderai-media-toolkit](https://github.com/AzenYes/leaderai-media-toolkit) | 290 | 自媒体技能包：口播文案、口播剪辑，以及从一个选题直接做发光线描风格知识讲解动画 | 📱🀄📺 |
| **B** | 61 | [liangdabiao/whiteboard-explainer](https://github.com/liangdabiao/whiteboard-explainer) [样片](https://www.bilibili.com/video/BV1z4YW6UEER/) | 120 | 讲解稿变成真手绘白板动画，笔画逐笔绘制并帧级对齐旁白 | 🀄 |
| **B** | 60 | [cth9191/animate](https://github.com/cth9191/animate) | 3.0k | 纯代码画布程序化动画：剪纸、手绘、像素等风格的讲解短片 | 📱 |
| **B** | 60 | [Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill) | 1.9k | 带旁白的代码绘制纪录片或解说短片，镜头、图章、数字随人声同步 |  |
| **B** | 60 | [yogendra-yatnalkar/storyboard-ai](https://github.com/yogendra-yatnalkar/storyboard-ai) [样片](https://github.com/user-attachments/assets/433e86bc-7ad4-433b-8b09-117e1f3af9e9) | 186 | 一句话生成带旁白字幕的白板手绘动画 | 💰 |
| **B** | 60 | [HarleyCoops/KimiK3Manim](https://github.com/HarleyCoops/KimiK3Manim) [样片](https://github.com/HarleyCoops/KimiK3Manim/blob/HEAD/assets/MeltingSpace.mp4) | 144 | Kimi K3 多智能体生成的数学物理 Manim 讲解动画，含3D长片 | 💰 |
| **B** | 60 | [howoneai/xiaolin-explainer-packaging](https://github.com/howoneai/xiaolin-explainer-packaging) [样片](https://github.com/howoneai/xiaolin-explainer-packaging/raw/main/docs/demo_wall.gif) | 78 | 把出镜口播片段包装成小Lin说风格财经讲解视频的 Remotion skill | 🀄 |
| **B** | 59 | [gnipbao/vibe-zhishi](https://github.com/gnipbao/vibe-zhishi) [样片](https://github.com/gnipbao/vibe-zhishi/blob/HEAD/docs/showcase.jpg) | 25 | 选题到成片的 Vibe 知识大赏抖音知识短片，BGM 卡点，附多平台封面文案<br><sub>👀 看过九期成片封面：质感统一，中文标题排版讲究；规则来自投放数据</sub> | 🀄👀 |
| **B** | 58 | [3b1b/manim](https://github.com/3b1b/manim) | 97.7k | 3Blue1Brown 作者的 Python 动画引擎，做数学讲解视频 | 📺 |
| **B** | 58 | [shuyicc/MathLens](https://github.com/shuyicc/MathLens) [样片](https://github.com/shuyicc/MathLens/blob/HEAD/resource/output.mp4) | 360 | 粘贴一道数学题，自动出带中文配音的 Manim 讲解动画视频，8 步流程 | 🀄⚠️ |
| **B** | 57 | [SpeedPainterOrg/explainer-video](https://github.com/SpeedPainterOrg/explainer-video) [样片](https://cdn.jsdelivr.net/gh/SpeedPainterOrg/explainer-video@v0.5.1/assets/explainer-video-demo.mp4) | 63 | Codex 插件：文本、网页或文档转带旁白的手绘讲解视频 | 🀄💰 |
| **B** | 57 | [saturnman/manim_turorial](https://github.com/saturnman/manim_turorial) [样片](https://www.bilibili.com/video/av84552858) | 17 | Manim 教程：基础图形、动画、更新器、3D，附 B 站视频 | 📺 |
| **B** | 56 | [ManimCommunity/manim-voiceover](https://github.com/ManimCommunity/manim-voiceover) [样片](https://github.com/user-attachments/assets/12fa2621-a120-4ff4-9976-57d6d2bf1371) | 334 | 给 Manim 数学讲解动画加配音，按词触发动画，可用 AI 语音或自己录音 |  |

### 复刻爆款 · Remake a viral video

| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |
|:-:|--:|---|--:|---|---|
| **S** | 87 | [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) [样片](https://github.com/JuneYaooo/rea-video/blob/HEAD/docs/cases/videos/salted_egg.mp4) | 18.9k | 逐镜头拆解任意视频：拍摄、AI 生成还是代码，及如何复刻<br><sub>👀 原片与复刻并排对比可信；B 站多条实测称赞拆镜头这一步，但还没人晒出复刻成片</sub> | 🀄👀 |
| **S** | 82 | [edenfunf/reelmimic](https://github.com/edenfunf/reelmimic) [样片](https://github.com/edenfunf/reelmimic/blob/HEAD/docs/assets/demo-sugar.gif) | 2.1k | 拆解参考视频的节奏与画风，用多 agent 做同风格的 2D 动画片<br><sub>👀 复刻出的 2D 动画角色可爱、镜头完整</sub> | 🀄👀 |
| **A** | 82 | [kaomei/explainer-video](https://github.com/kaomei/explainer-video) [样片](https://kaomei.github.io/explainer-video/) | 470 | 132 套 Three.js、WebGL、Canvas 模板，复刻 100 多个热门 YouTube 讲解频道风格，一句话出 1080p 成片 | 📱🀄 |
| **A** | 78 | [blixvip/MotionClone](https://github.com/blixvip/MotionClone) [样片](https://github.com/blixvip/MotionClone/blob/main/docs/images/motionclone-in-action.gif) | 724 | 参考视频重建为可编辑的 HyperFrames 项目，并对比原片后导出 MP4<br><sub>👀 样片是工具界面演示</sub> | 🀄👀 |
| **A** | 74 | [kodlaciz/yumurta-stili](https://github.com/kodlaciz/yumurta-stili) [样片](https://github.com/kodlaciz/yumurta-stili/blob/HEAD/ornek/is-odasi.mp4) | 120 | 按实测数据复刻蛋头2D人物加3D世界的竖屏故事短片 | 📱 |
| **A** | 71 | [nexu-io/openmotion](https://github.com/nexu-io/openmotion) | 19.8k | 上传参考视频或贴链接，agent 用 HTML 复刻并换成自己内容 | 🀄📺 |
| **A** | 70 | [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 33.2k | 给 agent 一套视频工作流语言，克隆爆款视频并替换内容 | 🀄🧪📺 |
| **A** | 70 | [fendouai/ViralForge](https://github.com/fendouai/ViralForge) [样片](https://cdn.jsdelivr.net/gh/fendouai/ViralForge@main/public/media/en/glow.mp4) | 583 | 拆解爆款视频脚本生成 Viral DNA 报告，替换产品后导出可编辑工程与 10 个变体 | 🀄 |
| **B** | 68 | [PopostAI/popost](https://github.com/PopostAI/popost) [样片](https://github.com/PopostAI/popost/releases/download/readme-media-20261214/case-t02-remake.mp4) | 245 | 粘贴社交链接，复刻爆款视频与图文轮播 | 🀄 |

### MV与音乐 · Music videos

| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |
|:-:|--:|---|--:|---|---|
| **A** | 74 | [EGSECDA/vocaloid-style-mv-pipeline](https://github.com/EGSECDA/vocaloid-style-mv-pipeline) [样片](https://github.com/EGSECDA/vocaloid-style-mv-pipeline/blob/HEAD/docs/images/demo_16x9.mp4) | 347 | 给歌曲和歌词做 V 家手书风歌词 MV：Canvas2D 与 WebGL2 逐帧渲染，含 Blender 卡通 3D 镜头 | 📱🀄 |
| **A** | 74 | [wish-motion/skills](https://github.com/wish-motion/skills) [样片](https://github.com/wish-motion/skills/blob/HEAD/music-mv/docs/style-ink-wash.gif) | 254 | 纯代码音乐 MV（10 种画风）、Claude 同款几何宣传片、CC0 真乐器配乐三个技能 | 🀄 |
| **A** | 74 | [enraidev/lyricsenrai](https://github.com/enraidev/lyricsenrai) [样片](https://youtu.be/HwTq25rbjhs) | 90 | VS Code 风格动感歌词竖屏视频，120fps | 📱 |
| **A** | 73 | [10291124jcjc-dotcom/pixel-rpg-mv-skill](https://github.com/10291124jcjc-dotcom/pixel-rpg-mv-skill) [样片](https://github.com/10291124jcjc-dotcom/pixel-rpg-mv-skill/raw/main/docs/demo_unsent_draft.mp4) | 57 | 纯代码生成 16 位像素 RPG 风歌词 MV，1280x720 24fps，中文卡拉 OK 字幕 | 🀄 |
| **A** | 72 | [SyanChen7/dancing-notes](https://github.com/SyanChen7/dancing-notes) [样片](https://github.com/user-attachments/assets/d2bd6c9f-3c6a-42d2-ac9a-dcbd1495ab67) | 45 | 发光小球沿曲谱符头跳跃的 3D 曲谱动画 | 🀄 |
| **B** | 64 | [lintsinghua/paint-mv-skills](https://github.com/lintsinghua/paint-mv-skills) [样片](https://github.com/lintsinghua/paint-mv-skills/blob/HEAD/demo/midnight-studio.mp4) | 113 | 一首歌加歌词生成手绘水彩动画MV，p5.brush 无头 Chrome 逐帧渲染 | 🀄 |
| **B** | 61 | [Joker-chichi/claude-mv-skill](https://github.com/Joker-chichi/claude-mv-skill) | 301 | 用 p5.js 和 p5.brush 程序化画手绘水彩动画，做卡点 MV 和逐字卡拉OK歌词视频 | 🀄 |
| **B** | 61 | [makevoid/motion-graphics-music-video-skill](https://github.com/makevoid/motion-graphics-music-video-skill) [样片](https://youtu.be/MLxQCXH5-5o) | 244 | 给歌曲加提示词，出动效角色音乐MV | 💰 |

### 动效与风格 · Motion graphics & styles

| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |
|:-:|--:|---|--:|---|---|
| **S** | 95 | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) [样片](https://github.com/lemomo-ai/lemo-opuscar/releases/download/films/swiss-motion.mp4) | 29.5k | 99 种电影风格库，选一个风格，agent 用代码做出短片<br><sub>👀 瑞士平面风样片排版讲究、节奏清楚，99 种风格各有 demo</sub> | 📱🀄📺👀 |
| **S** | 89 | [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) [样片](https://github.com/alchaincyf/huashu-design/releases/download/v3.0.0/launch-3.0.mp4) | 32.2k | 一句话让 agent 做产品发布动画、可点击原型、PPT 和信息图<br><sub>👀 中文版式和动画完成度高，视频只是其中一项能力</sub> | 🀄👀 |
| **S** | 89 | [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) [样片](https://vincentwei1021.github.io/mg-styles-15/) | 4.9k | 15 种 MG 动态设计风格，各一支 10 秒成片，附提示词和完整源码<br><sub>👀 15 种 MG 风格差异明显，可当风格参照</sub> | 📱🀄👀 |
| **A** | 88 | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) [样片](https://github.com/ConardLi/garden-skills/blob/HEAD/dist/imgs/motion-showreel/afterglow.webp) | 16.7k | Agent Skills 合集，含代码渲染短视频 motion-showreel 与网页演示视频 skill<br><sub>👀 用户有人认可，也有人说有 AI 味、导出卡死</sub> | 🀄📺👀 |
| **S** | 86 | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) [样片](https://github.com/iart-ai/motion-skills/blob/HEAD/iart-showcase.gif) | 3.1k | 教 agent 做 MG 动画、图表动画、竖屏短视频和口播 B-roll 的技能包<br><sub>👀 样片风格多、色彩和字体完成度高</sub> | 📱🧪👀 |
| **A** | 85 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) [样片](https://vincentwei1021.github.io/video-shotcraft/showcase.html) | 26.9k | 抓取真实页面，套用镜头配方库，用 Remotion 做产品宣传片 | 🀄 |
| **S** | 84 | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) [样片](https://github.com/artemnovitckii/claude-animation-skills/blob/HEAD/docs/all-styles.gif) | 2.7k | 十六种风格竖屏动画 skill：PS2、Sims、Roblox、Vox 拼贴等<br><sub>👀 16 种竖屏风格，样片丰富且各不相同</sub> | 📱👀 |
| **A** | 83 | [alchaincyf/huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) [样片](https://github.com/alchaincyf/huashu-art-motion/blob/HEAD/assets/showcase/monet.gif) | 8.7k | 让 agent 把 36 种艺术风格做成会动的画作和讲解动画<br><sub>👀 首页样片是像素游戏仿作，看不出讲解能力</sub> | 🀄👀 |
| **S** | 83 | [alchaincyf/huashu-motion](https://github.com/alchaincyf/huashu-motion) [样片](https://github.com/alchaincyf/huashu-motion/blob/HEAD/docs/media/hero.gif) | 3.7k | agent 做产品发布 MG 动画、配乐，并在浏览器里点帧改稿<br><sub>👀 产品发布片质感好，偏商业宣传</sub> | 🀄👀 |
| **S** | 83 | [gnipbao/story-to-handdrawn-video](https://github.com/gnipbao/story-to-handdrawn-video) [样片](https://story-handdrawn-style-library.vercel.app/demo/) | 2.6k | 中文故事或图片生成 3:4 竖屏手绘日记漫画动画，可逐层绘制或翻书<br><sub>👀 中文手绘多种画风切换，画面好看（插图由生图模型出）</sub> | 📱🀄👀 |
| **A** | 83 | [ythx-101/live-panel-skill](https://github.com/ythx-101/live-panel-skill) [样片](https://github.com/ythx-101/live-panel-skill/blob/main/examples/loop-poteto/preview-dark.webp) | 886 | 一个 JSON 配置渲染成会动的架构图/信息图 mp4，适合 X 与小红书 | 📱🀄 |
| **A** | 82 | [actionow-ai/vvv](https://github.com/actionow-ai/vvv) [样片](https://github.com/actionow-ai/vvv/blob/main/docs/assets/album-vertical.mp4) | 592 | 可复用的婚礼视频模板，agent 套用做卡点相册、片头等，含 9:16 版 | 📱🀄 |
| **A** | 82 | [BubbleBrainBB/BB-Video](https://github.com/BubbleBrainBB/BB-Video) [样片](https://github.com/BubbleBrainBB/BB-Video/releases/download/samples/whiteboard.mp4) | 287 | 44 种风格的纯代码视频技能：白板讲解、网站宣传片、皮影、水墨等，含配音字幕配乐<br><sub>👀 中文白板风，画面偏素</sub> | 📱🀄👀 |
| **A** | 81 | [HRuiCcc/RuiC-motion-reel](https://github.com/HRuiCcc/RuiC-motion-reel) [样片](https://github.com/HRuiCcc/RuiC-motion-reel/blob/HEAD/docs/films/promo-deepseek-24s.mp4) | 211 | 一句话生成动效宣传片，画面与配乐全由代码产出<br><sub>👀 MG 宣传片中规中矩</sub> | 📱🀄👀 |
| **A** | 81 | [Zane-0x5a/remotion-director](https://github.com/Zane-0x5a/remotion-director) [样片](https://cdn.jsdelivr.net/gh/Zane-0x5a/remotion-director@master/docs/assets/promos/hero-opus-5-5-a.mp4) | 52 | 一句话需求，AI 自己设计并渲染出完整动效短片<br><sub>👀 大字排版张力强</sub> | 📱🀄👀 |
| **A** | 80 | [threeaus/creator-style-kit](https://github.com/threeaus/creator-style-kit) [样片](https://github.com/threeaus/creator-style-kit/releases/latest) | 64 | 18 套 9:16 竖屏 HyperFrames 风格，含字体配色音效，内容一键套用<br><sub>👀 竖屏数据卡风格多，偏模板</sub> | 📱🀄👀 |
| **A** | 79 | [vibe-motion/skills](https://github.com/vibe-motion/skills) [样片](https://img.laosunwendao.com/skill-uploads/916118e2be5c4b33a8c16f35a3b12200.gif) | 2.8k | 一组动效 skill：透视错觉、K线、黑胶、3D 地球、品牌发布片等<br><sub>👀 低多边形 3D 场景好看</sub> | 🀄🧪👀 |
| **A** | 79 | [fourzkw/dsh-drawai](https://github.com/fourzkw/dsh-drawai) [样片](https://fourzkw.github.io/dsh-drawai/#tour) | 1.1k | 在 DeepSeek Harness 里与 AI 共改同一工程：画图、MG 动画、产品演示、剪辑 | 🀄 |
| **A** | 77 | [nexu-io/html-video](https://github.com/nexu-io/html-video) | 5.0k | agent 选模板填内容，用 HTML 动画经无头 Chromium 和 ffmpeg 渲染成 MP4 | 🀄 |
| **A** | 77 | [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) [样片](https://github.com/charlie947/motion-graphics-skills/blob/HEAD/assets/readme/demo-launch.gif) | 1.0k | 15 个 skill：发布片、动态图表、环形 GIF、Reel 导出等纯代码动效 | 📱🧪 |
| **A** | 77 | [deenukhan/animation-styles](https://github.com/deenukhan/animation-styles) [样片](https://github.com/deenukhan/animation-styles/blob/HEAD/media/videos/01_whiteboard.mp4) | 405 | 39 种画风（白板、水墨、浮世绘、像素等）的纯代码 5 秒动画，Claude 按所选画风重讲你的故事 | 📱 |
| **A** | 77 | [mografy/mografy](https://github.com/mografy/mografy) [样片](https://github.com/mografy/mografy/raw/refs/heads/main/docs/media/mografy-intro.mp4) | 87 | Claude Code 或 Codex 写 Canvas 代码做动效片，本地编辑器预览并导出 MP4、Lottie、SVGA<br><sub>👀 样片是界面演示，成片很简单</sub> | 📱🀄👀 |
| **A** | 76 | [alexgreensh/anidoodle](https://github.com/alexgreensh/anidoodle) [样片](https://github.com/alexgreensh/anidoodle/blob/HEAD/assets/readme/lesson.mp4) | 3.1k | 32 种手绘风格的插画、绘制延时、短片和讲解，由代码逐笔画出 | 📱 |
| **A** | 76 | [liyupi/ai-promo-video-maker](https://github.com/liyupi/ai-promo-video-maker) [样片](https://github.com/liyupi/ai-promo-video-maker/blob/main/docs/images/showcase.gif) | 542 | 一句话让 AI 调研产品、截图、卡点剪辑、配旁白，交付 4K 宣传片 | 📱🀄 |
| **A** | 76 | [YIAN6557/eian-riso-broll](https://github.com/YIAN6557/eian-riso-broll) [样片](https://github.com/YIAN6557/eian-riso-broll/blob/HEAD/demo/number.gif) | 380 | 口播稿转孔版双色风信息动画，输出 1080x1920 竖屏 mp4 | 📱🀄 |
| **A** | 76 | [blixvip/html-anime](https://github.com/blixvip/html-anime) [样片](https://github.com/blixvip/html-anime/blob/HEAD/media/film.mp4) | 284 | 写一句剧情，让 agent 用 HTML 逐帧画出日式赛璐珞风动画短片，HyperFrames 渲染 | 📱 |
| **A** | 75 | [feitangyuan/onetake](https://github.com/feitangyuan/onetake) [样片](https://github.com/feitangyuan/onetake/blob/HEAD/assets/hero-2.gif) | 5.2k | 一镜到底的产品发布片、预告片、功能演示动效 | 🀄⚠️🧪 |
| **A** | 75 | [Remocn/remocn](https://github.com/Remocn/remocn) [样片](https://cdn.remocn.dev/videos/remocn-v3.mp4) | 2.2k | 935 个 Remotion 组件加 Agent 插件，做产品演示、发布片、更新日志视频 |  |
| **A** | 75 | [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) [样片](https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-2-launch.mp4) | 1.8k | Remotion 导演式发布片、更新视频、预告，附 192 个成品动效 |  |
| **A** | 75 | [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) [样片](https://github.com/haidrrrry/claude-remotion-skill/raw/main/demo.mp4) | 1.8k | Remotion 动效 skill：Logo 动画、竖屏 Reels、字幕、产品讲解视频<br><sub>👀 样片只有一个标题动画，看不出能力</sub> | 📱👀 |
| **A** | 75 | [muchuanhung/make-demo-video](https://github.com/muchuanhung/make-demo-video) [样片](https://github.com/muchuanhung/make-demo-video/blob/HEAD/examples/showreel) | 47 | 把仓库、网址、PDF 或文字做成演示视频（MP4+GIF），可改分镜重渲 | 📱🀄 |
| **A** | 74 | [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) [样片](https://github.com/Barty-Bart/motion-graphics/blob/HEAD/docs/explainer-default.gif) | 1.8k | 六个 skill：口播 B-roll、产品发布片、产品演示、一镜到底故事、音效 | 🧪 |
| **A** | 74 | [JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation) [样片](https://github.com/JDhruv14/line-art-animation/blob/HEAD/media/village.gif) | 1.7k | SVG 线稿动画场景（人物行走、日夜循环），可逐帧捕获渲染成视频 |  |
| **A** | 74 | [derek-zhuolin/motion-skill](https://github.com/derek-zhuolin/motion-skill) [样片](https://github.com/derek-zhuolin/motion-skill/releases/download/v1.1.0-beta.1/motion-skill-reference.mp4) | 144 | 文案或录音编排成实拍混剪加MG动效的中文字幕视频，Remotion 工程 | 📱🀄 |
| **A** | 74 | [8533502-dev/deepseek-opus-motion-skill](https://github.com/8533502-dev/deepseek-opus-motion-skill) [样片](https://github.com/8533502-dev/deepseek-opus-motion-skill/blob/HEAD/docs/media/images/qingshan-side-by-side.gif) | 111 | 让 DeepSeek 按 Opus 流程做 Remotion 动效片 | 🀄 |
| **A** | 74 | [OrenFang/orencut](https://github.com/OrenFang/orencut) [样片](https://github.com/OrenFang/orencut/blob/HEAD/docs/orencut-showcase.gif) | 98 | 33个可编辑静音动效组件，浏览器预览改标题并导出MP4 | 📱🀄 |
| **A** | 74 | [krisyangdev/motionboard](https://github.com/krisyangdev/motionboard) [样片](https://media.motionboard.app/launch-motionboard-motionboard.mp4) | 82 | HyperFrames skill，120 个镜头配方，复刻苹果等发布片的镜头并出 MP4 | 🀄 |
| **A** | 74 | [pyang5166/gbro-collage-info](https://github.com/pyang5166/gbro-collage-info) [样片](https://github.com/pyang5166/gbro-collage-info/blob/HEAD/demo/drawer.gif) | 58 | 口播稿转半调纸拼贴信息动画，输出 1080x1920 竖屏 mp4 带拟音 | 📱🀄 |
| **A** | 73 | [JamesDimachkie/make-the-film](https://github.com/JamesDimachkie/make-the-film) [样片](https://x.com/Jimosax/status/2127275816841310270) | 830 | 57 行 agent 技能：用自写渲染器代码做同步音画的短片与动效片 |  |
| **A** | 73 | [pengchujin/livecanvas](https://github.com/pengchujin/livecanvas) [样片](https://github.com/pengchujin/livecanvas/blob/main/docs/demos/zh/xiaomi.mp4) | 570 | 一句话做成带封面与动画的 Live 图，Remotion 渲染并导出 Live Photo 资源 | 🀄 |
| **A** | 73 | [motalim-ai/motion-starter-kit](https://github.com/motalim-ai/motion-starter-kit) [样片](https://youtu.be/yreYVMWULLc) | 78 | 阿拉伯语 README：给 agent 仓库链接加一句话，按 10 种风格用 Remotion 做动画片 | 📱 |
| **A** | 73 | [zhouyuechuan2025-ui/aipacking](https://github.com/zhouyuechuan2025-ui/aipacking) [样片](https://cdn.jsdelivr.net/gh/zhouyuechuan2025-ui/aipacking@main/docs/assets/guide/guide.mp4) | 74 | 给 16:9 真人口播 MP4 与 SRT 加标题、流程图、章节轴等画面包装 | 🀄 |
| **A** | 73 | [iart-ai/tiktok-video-skills](https://github.com/iart-ai/tiktok-video-skills) [样片](https://github.com/iart-ai/tiktok-video-skills/blob/HEAD/showcase.gif) | 51 | Reels/TikTok 短视频技能集：钩子节奏、逐字字幕、倒计时、字幕条 | 📱 |
| **A** | 72 | [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) [样片](https://github.com/howseen-ai/claude-motion-design/blob/HEAD/examples/howseen-launch/preview.gif) | 953 | 纯代码 HTML 加 Playwright 加 ffmpeg，做卡点发布片，含逐帧复刻模式 | 🧪 |
| **A** | 72 | [AbubakrChan/product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) [样片](https://github.com/AbubakrChan/product-launch-motion/releases/download/v2.0.0/launch-film-1080p60.mp4) | 615 | 贴网址出产品发布视频：一个形状不切镜，光标驱动变化，卡点音效，60 帧 |  |
| **A** | 72 | [kingselyjoe/video-shotcraft-dsh](https://github.com/kingselyjoe/video-shotcraft-dsh) [样片](https://youtu.be/gcVvRM_P3SM) | 228 | 电影感产品宣传片，152张镜头配方卡与模板 | 🀄 |
| **A** | 72 | [WoYun520/codefilm-studio](https://github.com/WoYun520/codefilm-studio) [样片](https://raw.githubusercontent.com/WoYun520/codefilm-studio/main/assets/readme/cover.webp) | 87 | 33 套纯代码 WebGL2 与 Canvas 宣传片风格包，输出 1080p60 产品发布片 | 🀄 |
| **A** | 71 | [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) [样片](https://github.com/pyang5166/gbro-collage-broll/blob/HEAD/assets/demo-purple.gif) | 2.1k | 把约 5 秒口播压成半调纸拼贴组装动画 B-roll，默认 9:16 | 📱🀄💰 |
| **A** | 71 | [mromidev/claude-blender-skills](https://github.com/mromidev/claude-blender-skills) [样片](https://www.youtube.com/watch?v=ZN-Ugd-4HDM) | 374 | 让 Claude 在 Blender 里规划、建模、打光、动画并渲染写实 3D 短片（夜景无人机、森林、雪夜车片） |  |
| **A** | 71 | [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) [样片](https://github.com/iart-ai/motion-design-skills/blob/HEAD/showcase.gif) | 327 | 动效设计技能包：时间曲线、字体、色彩、AE 与 Remotion 渲染、Logo 动画、动态背景 |  |
| **A** | 71 | [erduo1998-cell/erduo-broll-loop-engineering](https://github.com/erduo1998-cell/erduo-broll-loop-engineering) [样片](https://github.com/erduo1998-cell/erduo-broll-loop-engineering/blob/HEAD/docs/images/demos/homepage-showcase.gif) | 262 | 给口播视频的 SRT 做 B-roll 动效：导演、创作、审美审查多角色接力，交付逐镜成片与完整预览 | 🀄 |
| **A** | 71 | [Liamrjohnston/remotion-motion-graphics-skill](https://github.com/Liamrjohnston/remotion-motion-graphics-skill) [样片](https://github.com/Liamrjohnston/remotion-motion-graphics-skill/blob/HEAD/examples/openmontage-hook.mp4) | 200 | Remotion动效图形：agent流程图、运镜、终端演示 | 📱 |
| **A** | 71 | [soyenriquerocha/motion-architect](https://github.com/soyenriquerocha/motion-architect) [样片](https://github.com/soyenriquerocha/motion-architect/raw/main/docs/demo.gif) | 64 | 西语 Claude Code 代理：喂参考视频与品牌，Remotion 出 9:16、16:9、1:1、4:5 动效 | 📱 |
| **A** | 71 | [axtonliu/video-illustrator](https://github.com/axtonliu/video-illustrator) [样片](https://youtu.be/9zBcFp49VeU) | 54 | 用你的旁白和真实素材（书封、截图）做 20-60 秒六种风格的短片 | 🀄 |
| **A** | 70 | [nolangz/pixel2motion](https://github.com/nolangz/pixel2motion) [样片](https://nolangz.github.io/pixel2motion/) | 2.8k | 把位图 logo 转成 SVG 并生成 logo 动画、HTML 展示与 GIF 预览 |  |
| **A** | 70 | [cclank/lanshu-animated-architecture-diagram](https://github.com/cclank/lanshu-animated-architecture-diagram) [样片](https://github.com/cclank/lanshu-animated-architecture-diagram/blob/HEAD/assets/previews/claude-loops.gif) | 1.1k | 一份 JSON 生成黑底手绘风动态架构图，输出 Excalidraw、PNG、动图 GIF |  |
| **A** | 70 | [aaitor/skill-video-studio](https://github.com/aaitor/skill-video-studio) [样片](https://youtu.be/H6npd3uuqls) | 414 | 录制真实产品操作，用 HyperFrames 加片头、章节、CTA，做产品演示视频 |  |
| **A** | 70 | [SpaceZephyr/map-motion](https://github.com/SpaceZephyr/map-motion) [样片](https://github.com/SpaceZephyr/map-motion/blob/HEAD/docs/media/vlog_locate_dali.webp) | 145 | 基于高德真实数据的地图动效视频：vlog片头、徒步海拔、自驾、航线、3D地形 | 📱🀄 |
| **B** | 69 | [iart-ai/javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills) [样片](https://github.com/iart-ai/javascript-animation-skills/blob/HEAD/showcase.gif) | 99 | 纯JS画布逐帧动画短片，含代码合成配乐 |  |
| **B** | 68 | [langchain-ai/design-agent](https://github.com/langchain-ai/design-agent) [样片](https://www.youtube.com/watch?v=emId9_O2sU8) | 818 | 聊天驱动的设计 agent：品牌静图、幻灯片、图表与 HyperFrames 动效片 | 🀄💰 |
| **B** | 68 | [unclejobs-ai/motion-video-skill](https://github.com/unclejobs-ai/motion-video-skill) [样片](https://github.com/unclejobs-ai/motion-video-skill/blob/HEAD/docs/assets/hero-clip.gif) | 186 | 15-90秒动效/角色宣传片，七阶段质检 |  |
| **B** | 68 | [sub-level/marketing-videos](https://github.com/sub-level/marketing-videos) [样片](https://www.youtube.com/watch?v=5LKApvTGNPg) | 92 | Claude Code 写 Remotion 营销片，配AI素材 | 📱 |
| **B** | 68 | [Phantom-Con-Artist/unparalleled-motion-design](https://github.com/Phantom-Con-Artist/unparalleled-motion-design) [样片](https://github.com/Phantom-Con-Artist/unparalleled-motion-design/raw/media/sett-film.gif) | 64 | 让 agent 导演而非幻灯片式动效片：调研、分镜、10 个测试过的转场配方 | 📱 |
| **B** | 68 | [hughminhphan/motion-kit](https://github.com/hughminhphan/motion-kit) [样片](https://github.com/hughminhphan/motion-kit/raw/main/examples/before-after/before-after.gif) | 56 | 让 agent 像动画师一样给 HyperFrames 与 GSAP 动效：按距离定时长、反应式错落 |  |
| **B** | 68 | [iart-ai/kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) [样片](https://raw.githubusercontent.com/iart-ai/kinetic-typography-skills/main/showcase.gif) | 56 | 文字动画 skill：逐字错落、拆分揭示、歌词与标题视频，覆盖 CSS、GSAP、Remotion |  |
| **B** | 67 | [noamdorr/saas-product-demo-video](https://github.com/noamdorr/saas-product-demo-video) [样片](https://www.youtube.com/watch?v=84dbi9LvWwM) | 96 | 20-60秒SaaS产品演示片：还原真实UI、节拍剪辑 |  |
| **B** | 67 | [revfactory/showreel](https://github.com/revfactory/showreel) [样片](https://github.com/revfactory/showreel/releases/download/v1.0.0/showreel-promo-120s.mp4) | 80 | Claude Code skill：一句话生成韩语 motion graphics 片，含调研、旁白、配乐、渲染与质检 |  |
| **B** | 67 | [every-app/video-skills](https://github.com/every-app/video-skills) [样片](https://www.youtube.com/watch?v=-szATdhtdDI) | 45 | 产品演示与预告片：故事板加你的旁白录音，Agent 做动画 |  |
| **B** | 66 | [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) [样片](https://github.com/Tejashmakwana/motionmaxxing/blob/HEAD/docs/media/hero.mp4) | 2.2k | 把 AI 做的平庸视频改成动效设计师水准的品牌发布片、字体动画 |  |
| **B** | 66 | [Hype-yolo/claude-motion-skill](https://github.com/Hype-yolo/claude-motion-skill) [样片](https://hypeyolo.com/motion/) | 183 | 按题目检索源码案例，改编成代码动画短片 | 🀄 |
| **B** | 66 | [imMamdouhaboammar/motion-graphics-skills](https://github.com/imMamdouhaboammar/motion-graphics-skills) [样片](https://github.com/user-attachments/assets/908e651d-f5f5-431c-afaa-ac5dd38100d4) | 89 | 64 个动效 skill，Claude Code 或 Codex 驱动 HyperFrames 做品牌片、宣传片、字体动画 | 📱 |
| **B** | 66 | [byungjunjang/motion-graphic-video](https://github.com/byungjunjang/motion-graphic-video) [样片](https://github.com/byungjunjang/motion-graphic-video/blob/HEAD/docs/media/promo.mp4) | 48 | 参考 216 条动效样本，Claude Code/Codex 做模式图形介绍片 |  |
| **B** | 65 | [tugrawork-creator/saas-motion-kit](https://github.com/tugrawork-creator/saas-motion-kit) [样片](https://github.com/tugrawork-creator/saas-motion-kit/releases/tag/v2.1) | 347 | 软件产品宣传与动效视频工具包：110 套视觉主题、24 种转场图谱，用 HyperFrames 与 Claude Code 制作 |  |
| **B** | 65 | [yuxuant2025/vision-video-in-a-weekend](https://github.com/yuxuant2025/vision-video-in-a-weekend) [样片](https://vimeo.com/1220601123) | 246 | 2-3分钟产品愿景视频：配音加Remotion场景模板 |  |
| **B** | 65 | [trunghaiy/appshot](https://github.com/trunghaiy/appshot) [样片](https://github.com/trunghaiy/appshot/blob/HEAD/examples/bookstreak/app-preview.gif) | 54 | 从代码库生成 App Store/Google Play 预览视频和网站演示视频 | 📱 |
| **B** | 65 | [acooldora/launch-video-skills](https://github.com/acooldora/launch-video-skills) [样片](https://github.com/acooldora/launch-video-skills/blob/HEAD/examples/compare/compare-1.mp4) | 42 | 产品网址生成 20 秒 1080p 60fps 发布片，附 7 组前后对比 |  |
| **B** | 65 | [iart-ai/map-animation-skills](https://github.com/iart-ai/map-animation-skills) [样片](https://github.com/iart-ai/map-animation-skills/blob/HEAD/showcase.gif) | 42 | Vox 风格地图动画：镜头缩放、路线绘制、标记、区域高亮 |  |
| **B** | 64 | [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) [样片](https://github.com/user-attachments/assets/056b46e9-7379-4e71-b825-20fb9f8e9555) | 3.6k | 基于 HyperFrames 的剪辑与动效套件：去停顿、加字幕、做 MG 动画 |  |
| **B** | 64 | [mattypark/Motion-graphics-skill](https://github.com/mattypark/Motion-graphics-skill) [样片](https://www.instagram.com/reel/DeImcItix7Z/) | 278 | 用代码渲染动效视频：MG 动画、口播素材剪辑、3D 产品镜头、配音与音效混音 | 📱 |
| **B** | 64 | [kangarooking/promo-creator-skills](https://github.com/kangarooking/promo-creator-skills) [样片](https://www.bilibili.com/video/BV11h5t6dELW/) | 130 | 产品宣传片全流程：简报、分镜、HyperFrames剪辑、BGM | 🀄 |
| **B** | 64 | [Changroro/code-video](https://github.com/Changroro/code-video) [样片](https://github.com/Changroro/code-video/raw/main/docs/hero-45s.mp4) | 71 | 研究主题后，用 HTML Canvas 逐帧画出手绘或 8-bit 风 MP4，含合成配乐 |  |
| **B** | 64 | [yammaku/typewriter-video](https://github.com/yammaku/typewriter-video) [样片](https://github.com/user-attachments/assets/e2319d8e-36b2-43f9-aca2-5aa4d427adf5) | 42 | VS Code 风格逐字打字机动画，配机械键盘音效，8 套主题 | 📱🀄 |
| **B** | 63 | [Kianzzz/xilo-opus-video](https://github.com/Kianzzz/xilo-opus-video) | 489 | Claude 先给三个方案和预览，确认后用代码（Canvas、WebGL、Remotion 等）渲染动效短片 | 📱🀄 |
| **B** | 63 | [rjmahesh/ui-redline-walkthrough](https://github.com/rjmahesh/ui-redline-walkthrough) [样片](https://github.com/rjmahesh/ui-redline-walkthrough/raw/main/examples/chat-response-redesign.mp4) | 68 | 前后对比 UI 截图转红线批注动画，导出 HTML 与 MP4 |  |
| **B** | 62 | [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) | 3.8k | 让 agent 当动效设计师，做开场、宣传、产品演示和讲解的单个 HTML 动画 | 📱 |
| **B** | 62 | [op7418/guizang-product-video-skill](https://github.com/op7418/guizang-product-video-skill) | 1.0k | 读代码库复用真实产品组件，做软件更新宣传片并写配乐、音效 | 🀄🧪 |
| **B** | 62 | [xiejunjie524/handdraw-story-video](https://github.com/xiejunjie524/handdraw-story-video) [样片](https://github.com/xiejunjie524/handdraw-story-video/blob/main/examples/soy-milk-at-4am/preview.jpg) | 825 | 7–9 幅手绘故事图做成 40 秒竖屏线稿显现再渐变上色的视频 | 📱🀄 |
| **B** | 62 | [GTKottman/mortiflix-oss](https://github.com/GTKottman/mortiflix-oss) [样片](https://youtu.be/53bRoQENmSA) | 721 | Claude 分阶段做动效视频，每阶段你来批准，含竖屏社媒短片 | 📱💰 |
| **B** | 62 | [mileson/chaojifeng-video-design](https://github.com/mileson/chaojifeng-video-design) [样片](https://github.com/mileson/chaojifeng-video-design/blob/main/styles/opuscar-caption-news/preview.jpg) | 584 | 面向 agent 的视频方法论：59 套风格、音乐驱动三维世界、竖屏产品宣传片 | 📱🀄 |
| **B** | 62 | [gongnyang/awesome-ai-motion](https://github.com/gongnyang/awesome-ai-motion) [样片](https://github.com/gongnyang/awesome-ai-motion/blob/HEAD/docs/hero.gif) | 412 | 637 条动效技法的指南与 skill，附参考片段和配方，可本地渲染 |  |
| **B** | 62 | [Remocn/remocn-studio](https://github.com/Remocn/remocn-studio) [样片](https://github.com/Remocn/remocn-studio/blob/HEAD/docs/assets/remocn-studio.gif) | 254 | 桌面应用：描述一句话，自己的编程 agent 生成真正的 Remotion 项目，实时预览并导出 mp4 |  |
| **B** | 62 | [dev-isaacmello/extreme-motion-design](https://github.com/dev-isaacmello/extreme-motion-design) [样片](https://github.com/dev-isaacmello/extreme-motion-design/raw/main/docs/media/apresentacao-2.0.gif) | 78 | Remotion 写动效片，配旁白、授权配乐和音效，交付前量化质检 |  |
| **B** | 62 | [norahe0304-art/30x-video](https://github.com/norahe0304-art/30x-video) [样片](https://norahe0304-art.github.io/30x-video/) | 66 | 输入品牌网址，Claude 用 Remotion 做 40 秒发布片，带 16 条设计规则 |  |
| **B** | 61 | [lemomo-ai/lemo-animi](https://github.com/lemomo-ai/lemo-animi) [样片](https://github.com/lemomo-ai/lemo-animi/releases/download/films/bobo-pancake.mp4) | 599 | 一句话用 Codex 做定格动画短片，八种材质风格，木偶由生图模型绘制 | 🀄💰 |
| **B** | 61 | [leosssvip-dot/remotion-ad-video-skill](https://github.com/leosssvip-dot/remotion-ad-video-skill) [样片](https://github.com/user-attachments/assets/98b0fb8f-e05f-4743-a4d2-ca0b01c1e2d0) | 112 | 从商品或App链接做可编辑广告视频 | 🀄 |
| **B** | 61 | [klsoen/opus-js-animations](https://github.com/klsoen/opus-js-animations) [样片](https://github.com/klsoen/opus-js-animations/blob/HEAD/docs/shaml-opening-2.8s.gif) | 42 | 导演式流程：听音频、出分镜，再用 JavaScript 逐帧渲染成片 |  |
| **B** | 59 | [Mort1d/motion-graphics-skills](https://github.com/Mort1d/motion-graphics-skills) [样片](https://github.com/Mort1d/motion-graphics-skills/blob/HEAD/media/demo.mp4) | 91 | 给链接或素材，agent 导演、写码动画、配原创音乐，渲染推广片 |  |
| **B** | 58 | [reactvideoeditor/remotion-templates](https://github.com/reactvideoeditor/remotion-templates) [样片](https://www.reactvideoeditor.com/remotion-templates) | 321 | 81 个免费 Remotion 动效模板：图表、文字、转场、Logo 揭示、片头片尾、背景 |  |
| **B** | 57 | [jeszhou/overlay-studio](https://github.com/jeszhou/overlay-studio) [样片](https://github.com/jeszhou/overlay-studio/blob/HEAD/docs/share.png) | 724 | 给口播视频加透明动效层：AI 按字幕编排 25 张动效卡，导出透明 MOV/WebM | 🀄 |
| **B** | 57 | [satyaxbt/reel-skills](https://github.com/satyaxbt/reel-skills) [样片](https://github.com/satyaxbt/reel-skills/blob/HEAD/README.md) | 43 | 66 种视频风格包，每包带 24 秒示例、代码和分镜 | 📱 |
| **B** | 56 | [bestagentkits/motion-video-skill](https://github.com/bestagentkits/motion-video-skill) [样片](https://x.com/goon_nguyen/status/2103332658151555231) | 175 | 卡点动效视频，含AI配音、字幕、音效与生成音乐 | 💰 |

### 全自动短视频 · One-click shorts

| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |
|:-:|--:|---|--:|---|---|
| **S** | 93 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) [样片](https://www.youtube.com/@OpenMontage) | 87.5k | agent 驱动的完整视频制作系统，含分镜审批、生成素材与成片合成<br><sub>👀 电影感强，画面依赖生成模型素材</sub> | 📱🀄🧪👀 |
| **A** | 80 | [fahniazz/claude-shorts-skills](https://github.com/fahniazz/claude-shorts-skills) [样片](https://www.youtube.com/shorts/ZavYvrUcA8Q) | 695 | Claude Code 技能：做 3D 卡通故事竖屏 Shorts、Minecraft 故事片与同步字幕<br><sub>👀 竖屏 3D 卡通故事，完成度中上</sub> | 📱👀 |
| **A** | 78 | [HKUDS/ViMax](https://github.com/HKUDS/ViMax) [样片](https://github.com/user-attachments/assets/5bad46b2-8276-4e1d-9480-3522640744b2) | 13.4k | 从创意、剧本或小说生成多镜头视频，带分镜和角色一致性<br><sub>👀 视频生成模型出片，电影感强，不是代码渲染</sub> | 🀄💰📺👀 |
| **A** | 77 | [huytranvan2010/AI-auto-generate-video](https://github.com/huytranvan2010/AI-auto-generate-video) [样片](https://youtube.com/shorts/LUAgRhPBONg) | 518 | 越南语文章或链接一条命令生成 1080x1920 竖屏短视频，含配音与音效 | 📱 |
| **A** | 77 | [anneheartrecord/charles-video-maker](https://github.com/anneheartrecord/charles-video-maker) [样片](https://www.douyin.com/video/7700211164583873834) | 105 | 文字稿出带配音字幕封面的竖版知识短视频，画面代码逐帧绘制 | 📱🀄 |
| **A** | 77 | [HeyChengC/bighead-collage](https://github.com/HeyChengC/bighead-collage) [样片](https://github.com/HeyChengC/bighead-collage/blob/HEAD/anchors/demo_hardcases01_30s.gif) | 101 | 给选题和文案出9:16大头拼贴人物故事短片，含配音音效和十项自查 | 📱🀄 |
| **A** | 75 | [ATH-MaaS/Pixelle-Video](https://github.com/ATH-MaaS/Pixelle-Video) [样片](https://www.bilibili.com/video/BV1WzyGBnEVp/) | 30.9k | 输入主题自动写文案、配图或视频、配音、加配乐并合成短视频 | 📱🀄 |
| **A** | 75 | [FireRedTeam/FireRed-OpenStoryline](https://github.com/FireRedTeam/FireRed-OpenStoryline) [样片](https://fireredteam-firered-openstoryline.hf.space/) | 3.8k | 用对话驱动的视频创作 agent，从素材到成片的故事线流水线 | 🀄 |
| **A** | 74 | [Finderchangchang/brewreel](https://github.com/Finderchangchang/brewreel) [样片](https://github.com/Finderchangchang/brewreel/releases/download/v0.9.0/brewreel-v0.9.0-talk-demo.mp4) | 201 | 产品简报出竖版宣传片，另有口播配画面和讲课视频 | 📱🀄 |
| **A** | 74 | [Chamanrajragu/purffle-shorts](https://github.com/Chamanrajragu/purffle-shorts) [样片](https://raw.githubusercontent.com/Chamanrajragu/purffle-shorts/main/docs/hero.gif) | 147 | 主题生成YouTube Shorts，含配音、素材、字幕与自动发布<br><sub>👀 AI 图配字幕的营销号样式</sub> | 📱🀄👀 |
| **A** | 73 | [BetaVersionHQ/beta-version-blox-studio](https://github.com/BetaVersionHQ/beta-version-blox-studio) [样片](https://youtu.be/qy-y6BFmXV0) | 54 | 一个想法或脚本生成 9:16 方块风 3D 动画短片 | 📱 |
| **A** | 73 | [SyedBahjat/claude-stickman-shorts](https://github.com/SyedBahjat/claude-stickman-shorts) [样片](https://github.com/SyedBahjat/claude-stickman-shorts/blob/HEAD/examples/videos/lasttrain-p1.mp4) | 53 | 火柴人互动故事短片，并可克隆任意视频格式，竖屏出 Shorts/Reels | 📱 |
| **A** | 72 | [qualixar/brief2mp4](https://github.com/qualixar/brief2mp4) [样片](https://youtu.be/aP2wHwG_dSA) | 122 | 写一份 brief 出成片 MP4：动效、讲解、纪录片、Shorts、3D 动画 | 📱 |
| **A** | 71 | [trustfuture/simon-skills](https://github.com/trustfuture/simon-skills) [样片](https://github.com/trustfuture/simon-skills/releases/download/readme-assets-v1/inv-hook.gif) | 592 | 一句选题出片的不露脸视频 skill：调查长片与手绘白板讲解 | 🀄 |
| **A** | 70 | [talsiach/take-one](https://github.com/talsiach/take-one) [样片](https://github.com/user-attachments/assets/f2e005dc-b6b0-4023-b3d7-9bd958643022) | 553 | 一句话出发布片、广告或 MV：定创意写脚本、做画面配音乐剪辑，再审看修改 |  |
| **B** | 69 | [869413421/ai-moive-studio](https://github.com/869413421/ai-moive-studio) [样片](https://www.bilibili.com/video/BV1DpvaB8EDE/) | 1.7k | 小说剧本到角色、分镜、视频节点的无限画布 AI 视频创作工作台 | 🀄💰 |
| **B** | 69 | [CryptoYuyyy02/stickman-video-director](https://github.com/CryptoYuyyy02/stickman-video-director) [样片](https://github.com/CryptoYuyyy02/stickman-video-director/blob/HEAD/demo/icarus-b8.mp4) | 270 | 给 Muse 用的火柴人故事短片技能：分场生成、中文配音、配乐、字幕、ffmpeg 拼接 | 🀄 |
| **B** | 69 | [BetaVersionHQ/beta-version-toon-studio](https://github.com/BetaVersionHQ/beta-version-toon-studio) [样片](https://youtu.be/ogDCe4KX-Ag) | 101 | 想法或脚本生成9:16三维卡通短片，Claude Code 加 Blender | 📱 |
| **B** | 69 | [useapi/muse-api](https://github.com/useapi/muse-api) [样片](https://www.youtube.com/watch?v=OMUGbfRIO5E) | 96 | Meta Muse 接口示例：图生视频、30秒竖屏配音短片 | 📱🀄💰 |
| **B** | 68 | [lumtekvn/lumreels](https://github.com/lumtekvn/lumreels) [样片](https://github.com/lumtekvn/lumreels/blob/main/docs/img/readme/demo.webp) | 792 | 文字生成 1080x1920 竖屏视频，160 多种风格由 AI 现写 HTML/WebGL 场景 | 📱💰 |
| **B** | 68 | [liangdabiao/story-handdrawn-video](https://github.com/liangdabiao/story-handdrawn-video) [样片](https://www.bilibili.com/video/BV1PDuj61EWs/) | 58 | 中英文故事变 9:16 竖屏蜡笔手绘短视频，Agnes 文生视频加 edge-tts | 📱🀄 |
| **B** | 68 | [autoip/dreamfab](https://github.com/autoip/dreamfab) [样片](https://youtu.be/kA4J9kLOVVo) | 55 | AI agent 影音产线：短剧、MV、解说、广告、新闻，自动写本到上架 YouTube | 📱🀄💰 |
| **B** | 68 | [GoldLegendW80/llm-video-maker](https://github.com/GoldLegendW80/llm-video-maker) [样片](https://github.com/GoldLegendW80/llm-video-maker/blob/HEAD/media/reel.mp4) | 42 | 一句话生成 TikTok、YouTube 开场、产品宣传、数据讲解 MP4 | 📱 |
| **B** | 67 | [Alisa0808/vox-director](https://github.com/Alisa0808/vox-director) [样片](https://github.com/user-attachments/assets/ed08d230-7bcb-4b48-a17d-23c079208f9f) | 3.6k | 一个主题自动生成 Vox 风格纸拼贴讲解/广告片，含配音配乐字幕 | 📱💰 |
| **B** | 67 | [luispablovillasenor-afk/shorts-animados-claude](https://github.com/luispablovillasenor-afk/shorts-animados-claude) [样片](https://github.com/luispablovillasenor-afk/shorts-animados-claude/blob/HEAD/ejemplos/video-alejandro-caricatura.mp4) | 103 | 西语 skill：2D角色加3D世界的竖屏故事短片，或Blender写实3D | 📱 |
| **B** | 66 | [linyqh/NarratoAI](https://github.com/linyqh/NarratoAI) | 12.1k | 自动化影视解说：LLM 写文案、剪辑、配音、生成字幕 | 🀄 |
| **B** | 66 | [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) | 11.6k | 发一条消息，agent 生成火柴人动画视频，含脚本、配音和字幕<br><sub>👀 画面冲击力强；但用户报告长片内存爆满、有人改 34 版才做完 20 秒</sub> | 📱🀄👀 |
| **B** | 66 | [10291124jcjc-dotcom/ancient-rap-battle](https://github.com/10291124jcjc-dotcom/ancient-rap-battle) [样片](https://github.com/user-attachments/assets/9c620e92-4e5d-4da9-93ff-3ef39cfedbe6) | 265 | 一句话做古人说唱对决短视频：写词、做歌、即梦生成画面、对口型、剪辑字幕 | 🀄💰 |
| **B** | 65 | [liangdabiao/story-handdrawn-remotion](https://github.com/liangdabiao/story-handdrawn-remotion) [样片](https://www.bilibili.com/video/BV1a23Z6jEkn/) | 41 | 故事文本转手绘日记漫画风竖屏视频，文字到黑白到彩色三段擦除 | 📱🀄 |
| **B** | 64 | [openclaw-easy/ViralMint](https://github.com/openclaw-easy/ViralMint) [样片](https://github.com/openclaw-easy/ViralMint/blob/HEAD/docs/screenshots/clipper-bench.webp) | 230 | 本地AI剪辑器：长视频切片、脚本成片、动效图形 | 📱🀄 |
| **B** | 64 | [LordVayron/video-factory](https://github.com/LordVayron/video-factory) [样片](https://videofactory-tv.vercel.app) | 81 | agent 写本、调 Seedance 出片：UGC 广告、微短剧、情景喜剧、冥想长片 | 📱💰 |
| **B** | 63 | [blotato/contentskills](https://github.com/blotato/contentskills) [样片](https://github.com/blotato/contentskills/blob/main/docs/readme/themes/modern.jpg) | 762 | agent 写分镜、网页预览批注后出竖屏短视频，含多种主题风格 | 📱 |
| **B** | 63 | [openstory-so/openstory](https://github.com/openstory-so/openstory) [样片](https://assets.openstory.so/styles/action/canonical.mp4) | 732 | 贴入剧本生成角色一致、带配音配乐的多镜头短片 | 💰 |
| **B** | 62 | [SerenaMugua/news-documentary-video-skill](https://github.com/SerenaMugua/news-documentary-video-skill) [样片](https://github.com/user-attachments/assets/661547f4-ab29-413f-9653-6432000c270a) | 104 | 给新闻选题自动调研并代码渲染新闻纪实风 1080p 视频 | 🀄⚠️ |
| **B** | 61 | [HITsz-TMG/VideoClaw](https://github.com/HITsz-TMG/VideoClaw) [样片](https://github.com/user-attachments/assets/1d095b82-3a72-4acc-9ca1-3ff4a6189232) | 1.9k | 一句想法到剧本、分镜、视频模型出片的 AI 短剧与解说视频全流程 | 🀄💰 |
| **B** | 61 | [ersinkoc/AI-Video-Factory](https://github.com/ersinkoc/AI-Video-Factory) [样片](https://github.com/ersinkoc/AI-Video-Factory/blob/main/docs/assets/ai-video-factory-0.6.0-styles.png) | 867 | 一个主题生成带旁白的动画 YouTube 视频，也可出竖屏 Shorts 与 MG 片 | 📱 |
| **B** | 61 | [sonlovinbot-team/Muse-animated-short-film](https://github.com/sonlovinbot-team/Muse-animated-short-film) [样片](https://youtu.be/kysOeBo5Qtw) | 322 | 在 Muse AI 上从创意到成片的 2D 动画短片流程：角色、分镜、视频、旁白、ffmpeg 合成 | 📱💰 |
| **B** | 59 | [JiayiLu2003/Trend2Video-Pro](https://github.com/JiayiLu2003/Trend2Video-Pro) [样片](https://github.com/JiayiLu2003/Trend2Video-Pro/blob/HEAD/docs/assets/demo.gif) | 131 | 输入热点或链接，输出竖屏MP4加标题、缩略图、字幕、质检报告 | 📱 |
| **B** | 59 | [toki-plus/ai-video-workflow](https://github.com/toki-plus/ai-video-workflow) [样片](https://github.com/toki-plus/ai-video-workflow/blob/HEAD/assets/cover_demo_video.gif) | 115 | 桌面原型：提示词到文生图、即梦图生视频、配乐，FFmpeg 合成 | 🀄💰 |
| **B** | 59 | [Johnson-Jia/video-clipforge](https://github.com/Johnson-Jia/video-clipforge) [样片](https://github.com/Johnson-Jia/video-clipforge/blob/HEAD/docs/images/showcase/cover-daily.png) | 49 | 给个想法自动写稿、配音、做画面，出竖屏知识短视频和抖音文案 | 📱🀄 |
| **B** | 58 | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 149.1k | 输入主题或关键词，自动写脚本、配素材、字幕和配乐，合成短视频 | 🀄📺 |
| **B** | 58 | [tsensei/OpenReels](https://github.com/tsensei/OpenReels) [样片](https://github.com/user-attachments/assets/c4df8893-7764-43c3-b004-ef610fec710f) | 267 | 一个主题自动出竖屏短片：调研、脚本、配音、AI 图与视频、AI 配乐、动画字幕，Remotion 合成 | 📱💰 |
| **B** | 58 | [thuann-vn/claude-3d-animated-shorts](https://github.com/thuann-vn/claude-3d-animated-shorts) [样片](https://github.com/thuann-vn/claude-3d-animated-shorts/blob/HEAD/references/images/office-set.png) | 166 | 竖屏3D角色故事短片，three.js逐帧渲染 | 📱 |
| **B** | 58 | [WinkLore/cartoon-shorts-kit](https://github.com/WinkLore/cartoon-shorts-kit) [样片](https://github.com/WinkLore/cartoon-shorts-kit/blob/HEAD/docs/example_still.jpg) | 52 | 竖屏动画故事短片：扁平 2D 角色置于手绘 3D 场景 | 📱 |
| **B** | 56 | [Anil-matcha/zack-d-films-ai-video-generator](https://github.com/Anil-matcha/zack-d-films-ai-video-generator) [样片](https://github.com/user-attachments/assets/1e9933e3-4baa-4b5f-ab85-4ed3ac8a9849) | 172 | 一个主题生成3D黏土风竖屏科普短片 | 📱💰 |

### 作品源码 · Source of a finished film

| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |
|:-:|--:|---|--:|---|---|
| **A** | 78 | [Nyankomintsu/world-execute-me-lyric-mv](https://github.com/Nyankomintsu/world-execute-me-lyric-mv) [样片](https://www.bilibili.com/video/BV186pc65E68) | 658 | 用代码逐帧渲染的《world.execute(me);》同人歌词 MV，讲成与 Claude 的聊天 | 🀄 |
| **A** | 74 | [MisakaZentai/world-execute-me-dsh-pv](https://github.com/MisakaZentai/world-execute-me-dsh-pv) [样片](https://www.bilibili.com/video/BV1xCai6aE9g/) | 739 | 代码逐帧渲染的 TUI 风格同人 PV《world.execute(me);》 | 🀄 |
| **B** | 67 | [mexicat/pdoom-video](https://github.com/mexicat/pdoom-video) [样片](https://www.youtube.com/watch?v=5EoO5413dBY) | 4.1k | 由 Claude 写代码渲染的歌词卡拉 OK 音乐视频，帧由歌曲时间决定 |  |
| **B** | 67 | [JohnHeibel/PDoomVideo](https://github.com/JohnHeibel/PDoomVideo) [样片](https://youtu.be/8j-hR4fJywU) | 3.1k | Claude Opus 5.5 做的 P(doom) 歌曲音乐视频的完整源码<br><sub>👀 卡通方块角色可爱但简单</sub> | 👀 |
| **B** | 66 | [motion-canvas/examples](https://github.com/motion-canvas/examples) [样片](https://youtu.be/s1ZQnS_tOg0) | 1.2k | Motion Canvas 官方示例：周年片、视差、延迟光照等具体视频源码 |  |
| **B** | 66 | [sevenevesai/riso-windowseat](https://github.com/sevenevesai/riso-windowseat) [样片](https://seveneves.ai/riso/) | 330 | 单个 index.html 用 Canvas 2D 与 Web Audio 程序化绘制的孔版印刷风短片，附配套技能与渲染工具 |  |
| **B** | 65 | [ledbetterljoshua/functional-emotions-video](https://github.com/ledbetterljoshua/functional-emotions-video) [样片](https://x.com/eudaemonea/status/2102610626321490404) | 84 | Claude 写的手绘笔触风 MV，自制 WebGL2 笔触渲染器，歌曲 Suno 生成 |  |
| **B** | 64 | [heygen-com/hyperframes-launches](https://github.com/heygen-com/hyperframes-launches) [样片](https://hyperframes.dev/viewer/659498ab-d77e-48a8-a719-dd97adbbd3e5) | 770 | HeyGen 官方发布片的 HyperFrames 源码，含可换品牌的发布模板 |  |
| **B** | 62 | [zahT3/china](https://github.com/zahT3/china) [样片](https://github.com/user-attachments/assets/fd29a0ce-001c-4222-89ee-8253418c479a) | 521 | 百万播放宣传片《China》的代码、提示词与工作流，Claude Code 制作 | 🀄💰 |
| **B** | 60 | [remotion-dev/trailer](https://github.com/remotion-dev/trailer) [样片](https://youtu.be/gwlDorikqgY) | 1.2k | Remotion 官方宣传片的项目源码 |  |
| **B** | 57 | [remotion-dev/github-unwrapped](https://github.com/remotion-dev/github-unwrapped) [样片](https://www.githubunwrapped.com) | 1.3k | 为每个 GitHub 用户生成年度回顾视频的 Remotion 平台源码 |  |

### 渲染框架 · Engines & toolkits

| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |
|:-:|--:|---|--:|---|---|
| **A** | 85 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) [样片](https://static.heygen.ai/hyperframes-oss/homepage/showcase/hq/website-to-launch-v1.mp4) | 102.3k | 用 HTML 写视频、由 agent 驱动渲染的产品发布片、解说片和 YouTube 单集<br><sub>👀 官方发布片精致；但 B 站用户多说成片像 PPT、要反复抽卡，一条同题对比里比 Remotion 慢且贵</sub> | 🧪📺👀 |
| **S** | 85 | [dmtrKovalenko/fframes](https://github.com/dmtrKovalenko/fframes) [样片](https://github.com/user-attachments/assets/9fdfd7b6-121b-4b49-bbf4-6f34d240f3a5) | 7.1k | 用 Rust 把每一帧写成 SVG 树来渲染视频，配 agent 技能快速迭代<br><sub>👀 样片有艺术感，转场流畅</sub> | 📱👀 |
| **A** | 78 | [staryone/motlab](https://github.com/staryone/motlab) [样片](https://github.com/user-attachments/assets/5e2ff219-697c-459f-a273-f36cb11db1d1) | 784 | 场景即 canvas 代码的视频引擎，agent 按参考写场景，无头 Chrome 渲染到 4K<br><sub>👀 样片是产品演示，不是成片</sub> | 📱👀 |
| **A** | 76 | [ZLHad/OpenVideoHarness](https://github.com/ZLHad/OpenVideoHarness) [样片](https://zlhad.top/OpenVideoHarness/docs/site/?lang=en#studio) | 57 | 一句话让 agent 写代码出片，12 种片型、43 种风格、5 个引擎，带 Studio 复审窗口 | 📱🀄 |
| **A** | 74 | [PansaLegrand/dojo-video-engine](https://github.com/PansaLegrand/dojo-video-engine) [样片](https://github.com/PansaLegrand/dojo-video-engine/blob/HEAD/docs/assets/showcase/amd-earnings/AMD-Q3-2026.mp4) | 112 | TypeScript+JSON 的浏览器端视频引擎：场景编排、预览、导出MP4 | 📱 |
| **A** | 73 | [shadcn-labs/snapcn](https://github.com/shadcn-labs/snapcn) [样片](https://media.snapcn.dev/site/hero.gif) | 799 | 面向产品演示视频的 Remotion 组件库，含终端、设备框、文字出现等 21 个组件 |  |
| **A** | 73 | [AzurIce/ranim](https://github.com/AzurIce/ranim) [样片](https://github.com/AzurIce/ranim/blob/main/assets/hello_ranim.gif) | 668 | Rust 写的动画引擎，受 manim 启发，用代码定义场景渲染成视频 |  |
| **A** | 73 | [subroy13/handanim](https://github.com/subroy13/handanim) [样片](https://github.com/subroy13/handanim/raw/master/docs/source/_static/gallery/hero_showcase.gif) | 63 | Python 手绘白板动画库，带 TTS 旁白、粉笔音效、MCP 服务器 | 📱 |
| **A** | 72 | [midrender/revideo](https://github.com/midrender/revideo) [样片](https://github.com/midrender/revideo/blob/HEAD/packages/template/scramble.gif) | 4.3k | 用 TypeScript 描述场景并渲染成视频的引擎，含无头渲染 API |  |
| **A** | 72 | [0xS4N4TG/kinetograph](https://github.com/0xS4N4TG/kinetograph) [样片](https://github.com/0xS4N4TG/kinetograph/blob/main/docs/readme/hero.webp) | 580 | 无浏览器的程序化视频引擎：TS 或 HTML 写视频，Rust GPU 合成逐帧渲染 |  |
| **A** | 71 | [HoldMyBeer-gg/blenderwright](https://github.com/HoldMyBeer-gg/blenderwright) [样片](https://raw.githubusercontent.com/HoldMyBeer-gg/blenderwright/main/shuttle-launch.gif) | 254 | Blender 的 MCP 服务器，279 个工具，让 Claude 建模、打光、做关键帧动画并渲染 |  |
| **B** | 69 | [shinyobjectz/raea](https://github.com/shinyobjectz/raea) [样片](https://media.raea.io/#goose-learns-raea) | 6.3k | 用 React 和 TypeScript 写视频、动效、3D 与游戏，在本机 GPU 渲染 |  |
| **B** | 69 | [voyager-so/vork](https://github.com/voyager-so/vork) [样片](https://github.com/user-attachments/assets/03cfa020-be40-483a-89af-1ef77467b7a0) | 2.6k | 给 AI agent 用的 3D、特效、动效图形渲染引擎，代码出片 |  |
| **B** | 69 | [remotion-dev/template-three](https://github.com/remotion-dev/template-three) [样片](https://github.com/remotion-dev/template-three/blob/HEAD/demo.gif) | 130 | Remotion 加 R3F 起步模板，示例为3D手机展示 |  |
| **B** | 68 | [PansaLegrand/dojo-video-agent](https://github.com/PansaLegrand/dojo-video-agent) [样片](https://github.com/PansaLegrand/dojo-video-agent/blob/HEAD/docs/assets/showcase/amd-earnings/AMD-Q3-2026.mp4) | 178 | 本地开源视频编辑器，agent与你同轨编辑动效与解说 | 📱 |
| **B** | 68 | [francozanardi/papermotion](https://github.com/francozanardi/papermotion) [样片](https://github.com/user-attachments/assets/4e585b3d-4214-43ab-9fe0-a7b1aab6b924) | 50 | 给 AI agent 用的纸雕动画引擎，全代码生成画面与声音，无需素材 |  |
| **B** | 65 | [wangxin6x/AutoVideo-Agent](https://github.com/wangxin6x/AutoVideo-Agent) [样片](https://github.com/wangxin6x/AutoVideo-Agent/raw/main/docs/assets/demo.gif) | 87 | Markdown 脚本转分镜、场景卡、时间线、FFmpeg 出 MP4 的可复现流水线 |  |
| **B** | 65 | [zz41354899/SwiftClip](https://github.com/zz41354899/SwiftClip) [样片](https://swift-clip.vercel.app) | 49 | 30 余个 Remotion 视频模板，苹果浅色风格，附 Claude 插件 | 📱 |
| **B** | 63 | [STARDUSTLC666/dsh-remotion](https://github.com/STARDUSTLC666/dsh-remotion) [样片](https://raw.githubusercontent.com/STARDUSTLC666/dsh-remotion/master/docs/assets/intro/screen-zh.webp) | 51 | DeepSeek Harness 里用 React/Remotion 做视频，Studio 预览，本机渲染 MP4 | 📱🀄 |
| **B** | 62 | [receptron/mulmocast-cli](https://github.com/receptron/mulmocast-cli) [样片](https://x.com/mulmocast/status/1924682345065623719) | 483 | 用 MulmoScript 脚本描述内容，生成旁白视频、播客、幻灯片、漫画与 PDF | 💰 |
| **B** | 60 | [hhenrichsen/motion-canvas-commons](https://github.com/hhenrichsen/motion-canvas-commons) [样片](https://github.com/hhenrichsen/canvas-commons/releases/download/latest/output-big.gif) | 49 | Motion Canvas 组件库：滚动容器、代码块、网格等 |  |
| **B** | 59 | [jhartquist/claude-remotion-kickstart](https://github.com/jhartquist/claude-remotion-kickstart) [样片](https://youtu.be/z7Bkf3Vc63U) | 125 | Claude Code 加 Remotion 起步包，含组件和生图配音转写命令 |  |
| **B** | 59 | [Manim-Notebook/manim-notebook](https://github.com/Manim-Notebook/manim-notebook) [样片](https://github.com/user-attachments/assets/24eab702-e351-4cc9-8f7b-7b94c54b4072) | 50 | VSCode 扩展：交互预览 3b1b ManimGL 动画并导出视频 |  |
| **B** | 57 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 79.4k | 用 React 写视频，可由 agent 驱动或批量渲染 |  |
| **B** | 56 | [rainbowyuyu/manim_extend_rainbow](https://github.com/rainbowyuyu/manim_extend_rainbow) [样片](https://github.com/rainbowyuyu/manim_extend_rainbow/blob/HEAD/yty_manim/examples/squ_tex.png) | 207 | 面向算法/操作系统教学的Manim扩展组件库 | 🀄 |

### 合集 · Collections

| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |
|:-:|--:|---|--:|---|---|
| **A** | 72 | [Pluviobyte/video-production-skills](https://github.com/Pluviobyte/video-production-skills) [样片](https://github.com/Pluviobyte/video-production-skills) | 735 | AI 视频制作 skill 库：动效导演、参考视频复刻质检、片头包装 | 🀄 |
| **A** | 70 | [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) [样片](https://skillry.dev/ai-videos/opus-5-5) | 17.8k | 用 Claude Opus 5.5 写代码做出的爆款动画视频及其提示词合集 |  |
| **B** | 65 | [opusvideo/awesome-claude-video](https://github.com/opusvideo/awesome-claude-video) [样片](https://github.com/user-attachments/assets/0005d4cf-acdd-42aa-af16-dbebe167126d) | 260 | 用 Claude Opus 5.5 做的动画与视频作品合集，附原帖、提示词和实现指南 | 🀄 |
| **B** | 64 | [LeaddeOpenLab/awesome-opus-5-5-video-prompts](https://github.com/LeaddeOpenLab/awesome-opus-5-5-video-prompts) [样片](https://github.com/LeaddeOpenLab/awesome-opus-5-5-video-prompts/blob/HEAD/data/gifs/2103449416325890146.gif) | 207 | Opus 5.5 做动效、讲解、3D 视频的提示词合集，带预览 | 🀄 |
| **B** | 63 | [Anil-matcha/awesome-generative-ai-apps](https://github.com/Anil-matcha/awesome-generative-ai-apps) [样片](https://www.youtube.com/watch?v=X_kbyQyhgmI) | 897 | 50 个可自部署的 AI SaaS 模板合集，含视频生成与竖屏短视频应用 | 💰 |
| **B** | 62 | [Fangx-AI/fx-promo](https://github.com/Fangx-AI/fx-promo) [样片](https://fangx-ai.github.io/fx-promo/) | 2 | GPT-6.3 Astra 宣传片作品榜，12 个行业，可复制制作指令 | 📱🀄📺 |
| **B** | 60 | [mailes/awesome-claude-5-5-videos](https://github.com/mailes/awesome-claude-5-5-videos) [样片](https://workskill.tools/ai-videos/opus-5-5) | 20 | 587 个 Claude Opus 5.5 与 Fable 5.5 爆款视频及提示词的画廊 | 🀄 |
| **B** | 59 | [athemeroy/awesome-claude-5-5-videos](https://github.com/athemeroy/awesome-claude-5-5-videos) | 1.1k | 用 Claude 写代码做视频的 597 条来源帖、作品与已公开提示词合集 | 🀄 |
| **B** | 57 | [zhenbai123/GPT-code-video-skills](https://github.com/zhenbai123/GPT-code-video-skills) | 525 | 收录 662 个开源 AI 纯代码视频技能的十大分类手册，附逆向拆解脚本 | 📱🀄 |
| **B** | 56 | [frankxai/awesome-motion-design-agent-skills](https://github.com/frankxai/awesome-motion-design-agent-skills) | 354 | 动效设计技能合集：5 个可安装技能加 GSAP、Remotion、Rive、Lottie、3D 工具目录 |  |

### 其他 · Other

| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |
|:-:|--:|---|--:|---|---|
| **A** | 91 | [tt-a1i/archify](https://github.com/tt-a1i/archify) [样片](https://archify.si/gallery) | 109.8k | 让 agent 把想法生成可交互 HTML 图示，并可导出 1080p 讲解视频 | 🀄📺 |
| **A** | 81 | [Lanqiao-Luca/ai-video-marker](https://github.com/Lanqiao-Luca/ai-video-marker) [样片](https://github.com/Lanqiao-Luca/ai-video-marker/blob/main/assets/videos/reference-comic/preview.mp4) | 686 | AI 视频创作工作流：Python 像素动画示例、AI 漫画短片与分镜配乐方法<br><sub>👀 样片是生图动画，偏方法说明而不是工具</sub> | 📱🀄👀 |
| **A** | 78 | [HaD0Yun/CozyClay](https://github.com/HaD0Yun/CozyClay) [样片](https://cozyclay.org) | 1.8k | 浏览器里搭 3D 分镜预演，导出参考让视频模型照着生成成片<br><sub>👀 3D 预演导出给视频模型，样片偏暗</sub> | 🀄👀 |
| **A** | 77 | [whystrohm/shotkit](https://github.com/whystrohm/shotkit) [样片](https://whystrohm.com/shotkit) | 103 | 逐镜头规划与审片：分镜、品牌、帧生成与粗剪，Remotion 渲染多比例 | 📱🀄 |
| **A** | 77 | [yoruuuchan/create-blender-story-video](https://github.com/yoruuuchan/create-blender-story-video) [样片](https://github.com/yoruuuchan/create-blender-story-video/blob/HEAD/docs/media/poolcore.gif) | 97 | Blender 3D故事片流水线：分镜、渲染、剪辑、4K质检 | 📱🀄 |
| **A** | 76 | [ThinkFlowLab/OpenDirector](https://github.com/ThinkFlowLab/OpenDirector) [样片](https://github.com/ThinkFlowLab/OpenDirector/blob/main/docs/guides/assets/dota2-short-film.mp4?raw=true) | 863 | 本地优先的 AI 视频工作台：agent 生成素材、时间线剪辑、导出 MP4 | 🀄 |
| **A** | 76 | [gnawbit/tabretake](https://github.com/gnawbit/tabretake) [样片](https://github.com/gnawbit/tabretake/blob/HEAD/docs/examples/2048/comparison.gif) | 92 | 录一次网页操作，生成README GIF 和9:16演示视频，UI变了可重放<br><sub>👀 样片是网页录屏，不算成片</sub> | 📱🀄👀 |
| **A** | 75 | [ChrisHKAI/ChrisHKAI-Video](https://github.com/ChrisHKAI/ChrisHKAI-Video) [样片](https://github.com/ChrisHKAI/ChrisHKAI-Video/releases/download/films/isnail-intro.mp4) | 177 | 粘贴X链接，生成以博主为主角的3D乙烯玩具短片 | 🀄 |
| **A** | 73 | [veedstudio/open-edit](https://github.com/veedstudio/open-edit) [样片](https://github.com/veedstudio/open-edit/releases/download/launch-examples/openedit-astra.mp4) | 1.9k | agent 驱动的剪辑流水线：加字幕、动效、幻灯并渲染 MP4 |  |
| **A** | 73 | [cartesiancs/cartcut](https://github.com/cartesiancs/cartcut) [样片](https://github.com/cartesiancs/cartcut/blob/main/.github/result/r1.gif) | 845 | 面向 AI agent 的视频编辑器，Claude Code 经 MCP 剪辑并加动效字幕 |  |
| **A** | 72 | [win4r/video-director](https://github.com/win4r/video-director) [样片](https://github.com/win4r/video-director/blob/main/assets/demo.mp4) | 605 | Claude 技能：用 HTML/Canvas/Three.js 代码导演、构建并验证短视频 | 🀄 |
| **A** | 71 | [fantuan-lab/animated-sticker-studio](https://github.com/fantuan-lab/animated-sticker-studio) [样片](https://github.com/fantuan-lab/animated-sticker-studio/raw/main/examples/onigiri-cat/hero.webp) | 78 | 一张角色图生成整套动态聊天表情，按微信、Telegram、LINE 等规格导出 | 🀄 |
| **A** | 70 | [VelornLabs/velorn](https://github.com/VelornLabs/velorn) [样片](https://github.com/VelornLabs/velorn/blob/main/docs/readme/agent-editing.gif) | 564 | AI 视频工作站：可手动剪辑，100 多个 MCP 工具供 agent 剪辑与生成 | 🀄 |
| **B** | 69 | [Avijit07x/cursorcam](https://github.com/Avijit07x/cursorcam) [样片](https://github.com/Avijit07x/cursorcam/blob/HEAD/assets/demo.mp4) | 106 | 让 agent 点击网页应用并录出带点击放大的1080p 60fps演示MP4 |  |
| **B** | 65 | [michaelrubloff/splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough) [样片](https://github.com/michaelrubloff/splat-walkthrough/blob/HEAD/media/walk-street.gif) | 165 | 把高斯点云扫描做成手持漫游视频 |  |
| **B** | 65 | [zakariaf/cinecode](https://github.com/zakariaf/cinecode) [样片](https://zakaria.dev/cinecode/) | 45 | JSON 分镜转完整动画片，场景、角色、配乐全由代码生成 |  |
| **B** | 64 | [dillydog580/animate-roblox-characters](https://github.com/dillydog580/animate-roblox-characters) [样片](https://github.com/dillydog580/animate-roblox-characters/raw/main/docs/stylized-r6-walk-preview.gif) | 74 | Blender 里为 Roblox R6 与 R15 角色做动画并导出，附 GIF 预览 |  |
| **B** | 63 | [squall01337/mixamo-llm-mocap](https://github.com/squall01337/mixamo-llm-mocap) [样片](https://github.com/squall01337/mixamo-llm-mocap/blob/HEAD/media/showcase.gif) | 492 | 把固定机位视频转成 Mixamo 角色的 Blender 骨骼动画，可渲染对比预览 |  |
| **B** | 59 | [malhotra5/Manim-Tutorial](https://github.com/malhotra5/Manim-Tutorial) [样片](https://www.youtube.com/watch?v=AYCJHLIlbW0) | 833 | 3b1b manim 数学动画引擎的入门教程与示例 |  |
| **B** | 59 | [remi-kailli/blender-procedural-animation-skill](https://github.com/remi-kailli/blender-procedural-animation-skill) [样片](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/HEAD/media/octet_final.mp4) | 163 | agent用Blender脚本导演并渲染短3D片 |  |
| **B** | 59 | [LaplaceYoung/dsh-directorx](https://github.com/LaplaceYoung/dsh-directorx) [样片](https://github.com/LaplaceYoung/dsh-directorx/blob/HEAD/docs/assets/demo.mp4) | 54 | DeepSeek Harness 内的视频 Agent：分镜板、AI 生成、粗剪、质检 | 🀄💰 |
| **B** | 59 | [erduo1998-cell/vidmuse-video-creator](https://github.com/erduo1998-cell/vidmuse-video-creator) [样片](https://github.com/erduo1998-cell/vidmuse-video-creator/blob/HEAD/docs/demos/vidmuse-h3-4k-demo.mp4) | 49 | 通过 VidMuse 云端生成图片、视频和字幕 B-roll 的 Agent 技能 | 🀄💰 |
| **B** | 58 | [open-ribbi/velocut](https://github.com/open-ribbi/velocut) | 453 | 浏览器内的多轨视频编辑器加可编辑 3D 导演台，Codex 通过 MCP 搭场景、调镜头并导出 MP4 | 🀄 |
| **B** | 57 | [xeronsh/KomaSlate](https://github.com/xeronsh/KomaSlate) | 414 | 本地优先的 AI 分镜与短片工作室：剧本拆解、角色锚点、分镜、视频生成，导出 MP4 与剪映草稿 | 📱🀄💰 |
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

- **Every repo is scored and graded.** The score has three parts:
  - evidence: GitHub stars, Bilibili plays, third-party test
  - what the README shows of the finished film
  - whether it runs free, installs in one line, and is maintained

  For the top 49 repos we looked at 12-frame contact sheets of the samples and read GitHub issues, Bilibili comments and third-party reviews before finalising the grade (marked 👀). The score shows evidence and red flags; it does not show which tool makes the best film from the same brief — nobody, us included, has run that test for the niche explainer tools. See [docs/rubric.md](docs/rubric.md).
- **Sources go beyond GitHub.** We merged 11 similar lists and pulled the GitHub links from the descriptions of 758 Bilibili videos, where many Chinese tutorials and viral films publish their repos.
- **Flags for what actually stops you:** Chinese text, vertical 9:16, commercial use, required payment.

Data as of 2026-12-14. Rerun the scripts in `scripts/` to refresh.

## License

The list text and data are [CC0](LICENSE). Each linked repo keeps its own license; check it before use.
