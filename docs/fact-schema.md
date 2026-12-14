# 仓库事实提取说明

目标：为一份「AI / 代码做视频」的开源仓库合集，逐个仓库提取客观事实。打分由主会话按这些事实计算，你只提取事实、不打分。

## 输入

- 你的批次文件：`data/batches/bNN`，每行一个 `owner/repo`。
- 每个仓库的 README（截前 14KB）：`data/readmes/<owner>_<repo>.md`（斜杠换成一个下划线）。
- 星数、更新时间、许可证在 `data/candidates.tsv`，不用你提取。
- README 为空或看不懂时，可以用 `gh api repos/OWNER/REPO --jq '{license:.license.spdx_id,topics:.topics,homepage:.homepage}'` 补充。
- 不要 clone、安装或运行任何仓库代码；不要访问小红书、抖音。

## 输出

写到 `data/facts/bNN.jsonl`，每个仓库一行 JSON，字段如下（全部必填）：

```json
{"repo":"owner/repo",
 "in_scope":true,
 "category":"知识讲解",
 "makes":"一句中文，40 字内，说清楚做出来的是什么片子",
 "renderer":"HyperFrames|Remotion|Canvas/WebGL|Manim|Three.js|ffmpeg|视频生成模型|其他|未注明",
 "paid":"none|optional|required",
 "paid_what":"必需或可选的付费服务名，没有就空字符串",
 "vertical":"yes|no|unknown",
 "chinese":"yes|no|unknown",
 "sample":"none|image|video",
 "sample_url":"README 里最能代表成片的一个链接（gif/mp4/YouTube/B站/演示页），没有就空字符串",
 "install":"README 里的安装命令原文一行，没有就空字符串",
 "commercial":"yes|no|unknown",
 "notes":"40 字内，值得注意的限制或亮点，没有就空字符串"}
```

## 判定规则

- **in_scope**：仓库能做出视频或动效成片，并且是用代码或由 agent（Claude Code、Codex 等）驱动的，就是 true。以下是 false：只剪辑已有素材、只做字幕、翻译或配音、视频生成大模型本身、纯提示词集合、UI 动画库、论文列表、与视频无关。
  - 合集类仓库（awesome 列表、作品集）填 true，category 填「合集」。
- **category** 取一个：
  - 知识讲解：科普、讲解、教学
  - 动效与风格：MG 动效、字体动画、风格库、宣传片
  - 复刻爆款：逆向拆解、风格克隆
  - MV与音乐：音乐视频、卡点、音频可视化
  - 全自动短视频：一键成片、营销号流水线
  - 渲染框架：底层引擎或通用工具包
  - 作品源码：某一条具体成片的源码
  - 合集
  - 其他
- **vertical**：README 明确写支持 9:16 或竖屏，或者示例就是竖屏，填 yes；明确只做横屏填 no；没写填 unknown。
- **chinese**：成片能放中文字幕，或者 README 写了中文支持或中文样片，填 yes；没写填 unknown。仅仅有中文 README 也算 yes，在 notes 里注明「仅中文文档」。
- **sample**：README 里能看到成片（gif、mp4、视频链接、演示页）填 video；只有静态截图填 image；都没有填 none。
- **paid**：
  - required：不付费就出不了片，例如必须用付费视频模型 API 或付费云服务。
  - optional：免费能出片，付费只是增强，例如可选的 ElevenLabs 配音。
  - none：完全不需要付费。
- **commercial**：许可证是 MIT、Apache、BSD 之类允许商用的填 yes；明写非商用的（PolyForm Noncommercial、CC BY-NC，或 README 写了不能商用）填 no；没有许可证或看不出来填 unknown。
- 只写 README 里确实写了的内容，看不出来就填 unknown 或空字符串，不要猜。

## 完成后

回复一行：处理了几个、in_scope 几个、有没有读不到的仓库。
