# 每日 AI 热点写作流程（DAILY NEWS WORKFLOW）

> 这是**跨模型、跨电脑**的固定作业流程。任何读到本目录的 AI（Claude Code / Codex / Cursor / OpenCode / Gemini CLI …）
> 先读 ../gzh-article.md。选题篇数见 §1.2，快讯见 §0.3，逐版去 AI 味和组装见 §6。
> 触发词：`早报` / `今天的热点` / `每日 3 篇` / `按每日流程跑` / 用户直接贴 X「Today's News」截图。

---

## 0. 一次交付的定义

默认一篇，明确要求「每日 3 篇」时按三篇模式。每篇默认两版，预览落到 E:\WX\<YYYY-MM-DD>\。

| 项 | 规格 |
|---|---|
| 篇幅 | 每篇 900–1600 汉字（成稿后数一遍，别估） |
| 模板 | `minimal-tech`（默认，可按内容方向换，见 AGENTS.md 常驻约定） |
| 主题 | `dongpro`（默认，同上） |
| 配图 | 每篇 2–5 张（证据特别多可到 6，再多就拆篇），**内嵌在对应正文位置**，不堆文末 |
| 图注 | 普通配图**不写**（2026-10-30）。**例外**：§13c 可滑动长图**框外下方** 12px 引导行「短说明 · 往下划…」（旧版「↑ 上滑」灰字已废，见 components.md §13c） |
| 资源 | 单文件 HTML，图片用原格式的 base64 data URI，按原图使用 PNG、JPEG 或 WebP |
| 外壳 | `wrap_preview.py` 打包同稿各版，打开成品即可切换并复制当前版 |
| 归档 | 同时存一份 `E:\dong-skill\generated\<date>\`（gitignored） |

### 0.1 什么时候才会真的跑

| 情况 | 会跑吗 |
|---|---|
| 用户说 `早报` / `今天的热点` / `每日 3 篇` / `按每日流程跑` | 会 |
| 用户贴 X「Today's News」截图 | 会 |
| 用户只说「排版这篇」 | 不跑整套，只走排版 |
| 没人说话 / 只是打开了仓库 | **不会**。AI 没有定时器，需要一句触发词或系统任务计划 |

在本仓库里被唤醒但用户没给任务时，**主动问一句**「跑今天的早报，还是排版某篇稿子？」，不要沉默。

### 0.2 换电脑要改的三处

这份流程默认跑在 TD 的 Windows 机上，路径写死的地方只有三个，换机器照改。
**`install.ps1` / `install.sh` 跑完会自动打印这份清单并体检**（目录在不在、浏览器找没找到），照着改即可。

| 项 | 默认值 | 改哪里 |
|---|---|---|
| 成品根目录 | `E:\WX` | 本文件 §7、`AGENTS.md` |
| 仓库路径 | `E:\dong-skill` | 本文件 §6（`wrap_preview.py` 走相对路径 `..\engine-design`，别把目录拆散）、§7 |
| 浏览器 | 自动探测 Chrome / Edge | 一般不用改，`xshot.ps1` 会依次找 Program Files 与 x86 |

其余脚本（`crop.py` / `bands.py` / `inject_images.py`）都用相对路径，跟着仓库走。

### 0.3 快讯模式（限时交付，2026-11-18 用户定版）

**触发**：用户说「快讯」「X 分钟内写完」「先出快讯」等限时要求，且给了具体链接 / 截图。
**范本**：`E:\WX\2026-11-17\Polymarket 高赔率押 GPT-6.2 今天发 · 上次押周五已经鸽过一回.html`（808 汉字 5 图，新智元腔；腔调与结构参照它，但其配图只有原图属定版前旧例，**图类按本表新规**）。

| 项 | 快讯模式口径 |
|---|---|
| 内容范围 | **只写用户给定链接 / 截图里的事实，不掺别的选题**，每条素材都同步进正文 |
| 篇幅 | 600–1000 汉字（快讯，非 900–1600 标准篇） |
| 事实核验 | 仅用所给素材，不另搜背景。按真实出处区分个人、社区、媒体和官方，不从材料缺失推断官方没有动作。 |
| 配图 | **高清图片 + 高清截图两类齐全（铁律，2026-11-18 重申，快讯不豁免）**：带媒体推文 og:image 原图直取（`?format=jpg&name=orig`）；纯文字推文 DPR≥2 高清截图（说话部分）或双语卡片；同一条推文不重复放原图+截图；成品图合计 ≤6 张；长图铁律照旧 |
| 双语 | **照 §3.6 全套执行，不豁免**：英文推文截图 / 卡片一律上英下中，纯英文没翻译的图不交付；限时只压缩 websearch 与篇幅，不压缩图与翻译 |
| 腔调与版式 | 用户说快讯时默认快讯、备选新智元；按 ../gzh-article.md §4 选腔，默认 minimal-tech × dongpro |
| 不减的工序 | 串行组装（各版注入 → 一次打包）、质检四查、台账 `docs/sources/<date>.md`、**commit + push** 一条不少 |

---

## 1. 选题

### 1.1 信源清单（每天就抓这些站）

| 层级 | 站点 / URL 形态 | 页面里抓哪块 | 拿什么 |
|---|---|---|---|
| 选题 | X「Today's News」（用户截图） | 整屏 | 当天 3 条头条 |
| 选题（备） | `x.com/explore/tabs/news`、`x.com/i/trending` | — | **需登录，脚本抓不到**，只作人工参考 |
| 选题复现 | websearch | — | 原始推文链接、HF 卡、官方公告 |
| 官方 ★ | `huggingface.co/<org>/<model>` | 模型卡 README：简介 → benchmark 柱状图 → 完整基准表 → 许可证段 | 参数量、上下文、许可证、benchmark 全表 |
| 官方 ★ | `help.openai.com/en/articles/<id>-<slug>` | 正文中段：套餐表 / 额度变更条款 / FAQ | 价格、倍数、生效日期、grandfathering 窗口 |
| 官方 ★ | `openai.com/index/<slug>`、`anthropic.com/news`、`blog.google/technology/ai`、`ai.meta.com/blog`、`deepmind.google/discover/blog` | 文章正文 | 发布公告原文 |
| 官方 X | `x.com/<官方账号>`、`x.com/<user>/status/<id>` | 主页置顶 / 单条推文 | 官宣措辞、负责人解释 |
| 媒体 ○ | `marktechpost.com`、`thenextweb.com`、`techcrunch.com`、`theverge.com`、`venturebeat.com` | 文章正文 | 二手解读、补充数字 |
| 第三方榜 ○ | `lmarena.ai`、`artificialanalysis.ai`、`swebench.com`、`terminalbench.com` | 榜单表格 | 独立复现分数（有则加分） |
| 社区 △ | `reddit.com/r/LocalLLaMA`、`news.ycombinator.com`、X 普通用户推文 | 高赞评论 | 争议点、质疑（必须标「社区」） |

官方声明按原文，负责人和员工个人发言分别归属个人，媒体与社区说明具体来处和证据边界。

检索句式（explore 登录墙绕不过，用这个复现头条）：

```
websearch: "<头条英文标题>"
websearch: "<模型名> benchmark model card"
websearch: "site:help.openai.com <产品名> <变更>"
websearch: "<产品名> pricing change <月份> <年份>"
```

搜索结果里通常直接带 `x.com/i/trending/<id>`、原始推文、HF 模型卡、官方 help 文章。

### 1.2 选题规则

- 早报、今天的热点、按每日流程跑、/zaobao 或 Today's News 截图默认一篇。按可核验的 X 总热搜第 1、2、3 名顺序，取首个模型话题。前三均无模型话题时回复「今早热搜前三条都没有模型话题，今天先不写」。看不到排名时说明无法核实，请用户提供前三截图，不能把无法读取当成没有话题。
- 用户给定线索并明确要求写稿时直接按指定素材处理，不要求先入榜。
- 明确要求「每日 3 篇」时按 §1.1 从可靠来源选三条模型相关热点，不受前三限制。
- 3 篇不重复角度：**1 篇发布/泄露类 + 1 篇开源模型类 + 1 篇价格/额度类** 是常见最优组合；
- 有官方页面（blog / help center / Hugging Face 模型卡）的优先，纯社区传言最多 1 篇，且必须写清置信度。

---

## 2. 事实收集铁律

1. **不编数字**。没查到的就不写，不能据此断定未公开。
2. 在正文中自然交代来源，负责人或员工个人发言只归属本人，另区分以下来源。
   - 官方公告 / help center（最高）
   - 媒体转述（中）
   - 社区泄露、截图、传言（低，说明出处与证据限度）
3. 自报 benchmark 说明测试方与条件；第三方复现情况单独核实，不能默认没有复现。
4. 来源链接写入 §7.1 信源台账，正文结尾不列来源。
5. 日期、价格、倍数、上下文长度这类硬数字，写前进原文核对一遍。

---

## 3. 配图获取（三条路，按优先级）

### 3.1 公开 X 推文 → 截图（主力）

**关键**：X 会 403 掉 `HeadlessChrome` UA；必须传普通 Chrome UA。
**另一个坑**：预览面板里的 `browser.*` 工具**连不上 x.com**（`ERR_CONNECTION_CLOSED`），别在那上面浪费时间。

> 本节命令默认在 `gzh-skill\engine-wx\` 目录下执行（脚本用相对路径 `.\scripts\`）；
> 用 `powershell -ExecutionPolicy Bypass -File` 而不是 `pwsh -File`，免得目标机只有 PowerShell 5.1。

```powershell
# 单条推文：窄窗 640 宽 → 侧栏消失，只剩单列推文
powershell -ExecutionPolicy Bypass -File .\scripts\xshot.ps1 -Url "https://x.com/<user>/status/<id>" -Name "tweet1" -W 640 -H 1500

# 主页（含置顶/首条）：同参数即可
powershell -ExecutionPolicy Bypass -File .\scripts\xshot.ps1 -Url "https://x.com/nanbeige" -Name "nb_profile" -W 640 -H 1600

# 需要更清晰的字（价目表、提示框等小字截图）：加 -Scale 2，出 2 倍像素
powershell -ExecutionPolicy Bypass -File .\scripts\xshot.ps1 -Url "https://docs.devin.ai/desktop/models" -Name "devin_2x" -W 1300 -H 2600 -Scale 2

# 需要登录态的页面（x.com/explore/tabs/news、x.com/i/trending）：先弹出可见 Chrome 登录一次，
# 存到持久 profile；登录完关掉窗口，再传 -ProfileDir 复用登录态（不传则仍是一次性 profile）
#   第一步（弹窗登录，用户手动操作）：
#   chrome.exe --user-data-dir=%TEMP%\opencode\xprof https://x.com/i/flow/login
#   第二步（带登录态截图）：
powershell -ExecutionPolicy Bypass -File .\scripts\xshot.ps1 -Url "https://x.com/explore/tabs/news" -Name "explore" -W 640 -H 1600 -ProfileDir "$env:TEMP\opencode\xprof"
```

截图里会带「发帖 / 登录 注册」顶栏和底部「继续前往 X」按钮 → 用 `scripts/crop.py` 裁掉：

```powershell
python .\scripts\crop.py in.png out.png 52 50 640 1180
# 参数：左 上 右 下（像素），窗口 640 宽时正文从 x≈52 开始
```

窄窗 640 下，单条推文通常落在 `y = 55 … 1180`；具体坐标照 §3.5 的表，别凭感觉。

### 3.2 官方页面 → 截图

Hugging Face 模型卡、OpenAI help center、官方 blog 都可以直接整页截，再裁关键表格：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\xshot.ps1 -Url "https://huggingface.co/<org>/<model>" -Name "hf_model" -W 1500 -H 3400
python .\scripts\bands.py "$env:TEMP\opencode\hf_model.png" 80 770   # 先看内容块落在哪几行
python .\scripts\crop.py hf_model.png hf_table.png 86 1448 770 2524  # 再按 §3.5 的坐标裁
```

建议宽度：官方文档 1200；HF 表格 1500（否则第 4 列会被裁）。

### 3.3 原图直取（最高清）

推文页 HTML 的 `og:image` 就是原图（`pbs.twimg.com`，比截图清晰）：

```powershell
$r = Invoke-WebRequest "https://x.com/<user>/status/<id>" -UseBasicParsing `
      -Headers @{ 'User-Agent'='Mozilla/5.0 ... Chrome/124 Safari/537.36' }
[regex]::Match($r.Content,'property="og:image"\s+content="([^"]+)"').Groups[1].Value
```

拿到 URL 后 `Invoke-WebRequest -OutFile` 下载（`?format=jpg&name=orig` 取原尺寸）。

### 3.4 图片取舍

- 优先要**能证伪的图**：官方定价表、官方 benchmark 表、help center 条款、当事人推文；
- 不要同一条推文的截图 + 原图重复放；
- 一张图只服务一个论点；图下不写文字，这张图证明什么，写进紧邻的正文段落。

### 3.5 抓取位置（实测坐标，2026-10-26 验证）

截图参数 → 页面里取哪块 → 裁剪框，一一对应，照抄即可。页面改版后先跑 `scripts/bands.py` 重探边界，不要硬猜。

| 目标 | 截图参数 | 页面里取哪块 | `crop.py L T R B` |
|---|---|---|---|
| X 单条推文（长） | `-W 640 -H 1500` | 顶栏 0–55 裁掉，正文 x≈52 起，底部「继续前往 X」按钮 y>1180 裁掉 | `52 50 640 1180` |
| X 单条推文（短） | `-W 640 -H 1500` | 同上，正文 55–1060 | `52 55 640 1060` |
| X 主页首条 | `-W 640 -H 1600` | 头像/昵称 0–560，首条正文 560–1005 | `52 560 640 1005` |
| HF benchmark 柱状图 | `-W 1500 -H 3400` | 模型卡上部、简介下方，y≈935–1205，x 78–760 | `78 935 760 1205` |
| HF 完整基准表 | `-W 1500 -H 3400` | y≈1448–2524，**4 列必须 x 到 770**，否则末列被切 | `86 1448 770 2524` |
| OpenAI help 套餐表 | `-W 1200 -H 4200` | 正文中段，y≈715–950 | `28 715 790 950` |
| OpenAI help 变更条款 | `-W 1200 -H 4200` | y≈1340–1600 | `28 1340 760 1600` |
| 推文原图（最高清） | 不截图 | HTML `<meta property="og:image">` | 直接下载，`?format=jpg&name=orig` |
| 官方演示视频取帧 | pyppeteer `deviceScaleFactor: 3`，`video.screenshot()` | 打开推文页，`v.pause(); v.currentTime=<秒>`，等 1.5s 后对 `<video>` 元素截图 | 裁掉底部约 11.5% 的播放器控件条（进度条/静音/全屏） |

各站版心参考：X 窄窗 640 时左留白 ≈52–60px，右侧贴边；HF 1500 宽时左右各留 ≈78px；help center 1200 宽时左留白 ≈28px。

**探边界脚本**（页面高度/版式变了先跑它）：

```powershell
python .\scripts\bands.py "$env:TEMP\opencode\nb_hf_tall.png" 80 770
# 输出每段「有内容的行」起止，直接当 crop.py 的 T / B
```

### 3.6 高清截图 + 英文双语（铁律，2026-11-17 用户定版）

- **所有成品截图必须高清**（DPR ≥ 2）：`xshot.ps1` 加 `-Scale 2` 及以上；pyppeteer 裁推文用 `deviceScaleFactor: 2`；照片类成品图存 JPEG q88 控体积。模糊图不交付。
- **英文帖子一律双语呈现：上英文原文、下中文翻译**，按 `AGENTS.md`「英文博主发言」细则分两路：
  - 带配图 / 代码截图 / 视频的推文 → 保留高清截图（英文原文已在图里），图下烧半截中文翻译，重点词加粗，emoji 保留原样；
  - 纯文字推文 → 自制双语卡片（上英文黑字、下中文灰字，重点词两边同步加粗）；**卡片浮于横向渐变底上 `linear-gradient(to right, #8f94fb, #4e54c8)`，四边留 ≈18px@1x 渐变框（2026-11-22 用户定版）**。
- **所有推文截图一律裁掉底部「时间戳 · 日期 · 浏览数」行和互动栏**（回复/转发/点赞/收藏/分享），中文博主截图同样适用；DOM `<time>` / 引用块 y 坐标切底优先，无 time 元素用像素行探测兜底（方法细节见 `AGENTS.md` 英文发言细则）。
  - **中文长推截断兜底（2026-11-22）**：长推在 X 界面会被「Show more」截断、无头工具又不能点击展开时，用 PIL 按真实头像 / 昵称 / 认证徽章 / @handle 还原说话部分截图（全文不截断、无底栏无时间行，1500px 2.2x 画布），台账注明还原方式；脚本：`scripts/tweet_cards.py`（mode='shot'）。
- 质检加三条：模糊图判不合格；纯英文没翻译的图判不合格；截图底部带时间行/互动栏判不合格。
- **官方演示视频（如 ChatGPT/模型发布 demo）**：发布推文只挂视频、没有配图时，不走截图，直接逐帧取：pyppeteer 打开推文页 → `<video>.pause()` + `currentTime=<秒>` → 对 video 元素截图（DPR 3），取 1s / 中段 / 尾段三帧，裁掉播放器控件条。视频帧算高清原图，图下不写字，说明写进正文。

### 3.7 落点约定（哪些是交付物）

| 阶段 | 路径 | 是否交付 |
|---|---|---|
| 原始整页截图 | `%TEMP%\opencode\<name>.png` | 否，可随时清 |
| 裁好的配图 | generated/<date>/<slug>/images/ | 否，留存供修订 |
| 各版源稿 | generated/<date>/<slug>/body*.html | 否，留存供修订 |
| 图片映射 | generated/<date>/<slug>/images.json | 否，留存供修订 |
| 信源台账 | `E:\dong-skill\docs\sources\<date>.md` | **是**（入库，供下次复用） |
| 成品 | `E:\WX\<date>\<标题>_预览.html` | **是** |
| 成品备份 | generated/<date>/<标题>_预览.html | 否（gitignored） |

---

## 4. 写稿骨架（沿用 Terra / WorkBuddy 那几篇）

> **2026-11-16 起写稿口吻以 `references/writing-style.md` 为准**。开篇样例见 `references/writing-style-samples.md`，语料在 `references/writing-style-corpus/`。下面骨架仍有效；与旧「小标题可用问句」冲突时，**以 writing-style.md 为准：小标题用结论短句，不用问句**。


```html
<!-- 公众号标题栏 / 文件名已有标题：正文禁止再放 h1 与其下分隔线 -->

<p>正文开篇：直接写（禁止单独灰字导语段；禁止文内重复大标题；第一段就是正文）</p>
<h2>短钩子小标题（不复述本段要点）</h2>
  表格或卡片：官方数字，标注来源
<h2>另一段的短钩子</h2>
  对比表或左竖线列表
<h2>再一段短钩子</h2>
  适用 / 不适用 两张卡片；判断 + 置信度边界写在正文，不写进标题
<!-- 最后一句后不加文字页脚或来源列表，由 --article 添加分割线。 -->
```

写作口吻：**一律读 `references/writing-style.md`（唯一出处，不再维护第二套）**——§2 按题材选腔，套 §1 共用配方 + §3 该腔细则；开篇样例见 `references/writing-style-samples.md`，语料在 `references/writing-style-corpus/`。先硬事实后解读，不编数字/日期；社区消息交代来源与证据边界。

**硬禁令（重复强调）**：开篇不插灰字导语、不堆清单（硬事实放背景段或清单段）；h2 用结论短句、不带「一、二、三、」；标题只写在公众号标题栏 / 文件名，**成稿 HTML 正文禁止再放 `h1`**。

---

## 5. 排版规范（不可省）

正文中文文本用 `<span leaf="">` 包裹。为「斜杠资源君」新写科技稿时，按 references/writing-style.md §1.1 在各版原创分析中写入文字指纹并留存本地对照，润色后逐版检查。

1. 读 `references/wechat-compat.md`（内联样式、禁 flex/grid/position/var）。
2. 读 `references/components.md` §13 配图块（**唯一允许的图片样式**）：

```html
<img src="{{IMG_X}}" style="max-width:100%;width:100%;display:block;margin:14px 0 20px;box-sizing:border-box;" alt="..."/>
```

普通稿图下**不加图注**（2026-10-30；§13c 滑动长图的框外引导行除外）。`inject_images.py` 的一图一注校验因此需要加 `--allow-missing-captions`。

**按成图判断**：按 ../gzh-article.md §6 在手机和正文宽度查看。多行、短卡、稍长图直接展示，仅妨碍阅读的超长图用 references/components.md §13c，已有渐变底不重复叠加。

**§13c 滑动自测（2026-11-01 定，2026-11-22 更新）**：凡使用可上滑长图，交付前必须在预览页里对容器做真实滑动自测——确认裁切生效、渐变底衬内白字引导行可见、能滑到图底看完完整内容。自测未过不得交付。

3. 正文容器：`max-width:677px;margin:0 auto;background:#ffffff;padding:24px 18px 56px;`。
4. **不要多余底色**：卡片只用 `1px #ececec` 细边框，不加 `#f7f7f7` 灰填充；表格表头/行内代码的浅灰除外（有信息作用）。预览页外围（`preview-template.html` 的 `body`）一律纯白，2026-10-27 已把模板里的 `#eef0f2` 灰底永久改为 `#ffffff`，以后任何产出都不要灰底。
5. 强调色 `#615ced`，正文 `#141414`，次要 `#8a8a8a`，分隔线 `#efefef`。
6. **字号定版（2026-10-26 用户确认）**：
   - 文章大标题：**不要**在正文 HTML 里再写 `h1`（公众号标题栏已有）
   - 小节标题 `h2`：**17px**，字重 700（不要做成 20px 的大标题）
   - 小节标题**不带「一、二、三、」中文序号**；**禁止把段落要点写进小标题**（短钩子即可，详见 §4 小标题禁令）
   - 正文 15–16px / 行高 1.9–1.95；**不再使用灰字导语**；图下无文字；来源链接 14px 灰（成稿一般不放来源段）；**正文两端对齐** `text-align:justify`（2026-10-31；h1/h2/表头/§13c 提示除外）

---

## 6. 组装（串行，别并行）

默认两版，使用同一份 images.json，保证事实、来源、图片及图序一致。排版前逐版读 [去 AI 味](../humanizer-gzh-zh/SKILL.md) 完成四步润色与回核，保留不同口吻及文字指纹。长英文所在段左对齐，不用 inline-block 或 nowrap。检查各版后一次打包，--article 自动加文末渐变线。

```powershell
$env:PYTHONIOENCODING='utf-8'
# 仍在 gzh-skill\engine-wx 目录下执行

# 默认版与备选版正文使用同一套图片占位符
python .\scripts\inject_images.py body.html images.json out.html --allow-missing-captions
if ($LASTEXITCODE -ne 0) { throw '默认版图片注入失败' }
python .\scripts\inject_images.py body-alternate.html images.json out-alternate.html --allow-missing-captions
if ($LASTEXITCODE -ne 0) { throw '备选版图片注入失败' }

# 每版均检查正文和图片，校验通过后再打包
foreach ($body in @('out.html', 'out-alternate.html')) {
    python ..\engine-design\scripts\validate_gzh_html.py $body
    if ($LASTEXITCODE -ne 0) { throw "正文校验失败 $body" }
}
python ..\engine-design\scripts\wrap_preview.py out.html final.html --article --default-label "新智元" --variant "量子位" out-alternate.html
if ($LASTEXITCODE -ne 0) { throw '预览打包失败' }
Remove-Item -LiteralPath out.html, out-alternate.html
```

用户只要单版新稿时省略 --variant 及备选文件。纯排定稿仅处理原稿并省略 --article。

`images.json` 形如 `{"{{IMG_A}}": "C:\\path\\a.png", "{{IMG_B}}": "C:\\path\\b.png"}`。
PowerShell 5.1 用 `Set-Content -Encoding UTF8` 写出来会带 BOM，脚本已用 `utf-8-sig` 读，不用手改。

`inject_images.py` 自带两条硬校验，失败会直接退出、不产出半成品：

| 退出码 | 含义 | 处理 |
|---|---|---|
| 2 / 3 | 占位符没出现在正文 / 图片文件不存在 | 补占位符或改路径 |
| 4 | 残留 `{{` | 说明有图没配进 images.json |
| 5 | **一图一注对不上** | 本仓库口径是「图下不写文字」，一律加 `--allow-missing-captions`；不带这个参数会报 5 |

质检（四查）：

```powershell
Select-String final.html -Pattern '\{\{'   # 必须 0 命中
(Select-String final.html -Pattern 'data:image' -AllMatches | ForEach-Object { $_.Matches } | Measure-Object).Count
# 上一条必须等于默认版图片张数
Get-ChildItem <dir>                        # 交付目录只留最终成品
# 第四查（人工）切换各版，检查正文、图片及复制结果；各版长图都按 §13c 进行滑动自测
```

---

## 7. 归档与交付

- 成品：`E:\WX\<YYYY-MM-DD>\<标题>_预览.html`（用户主目录，按日期分文件夹）
- 备份：generated/<日期>/<标题>_预览.html（gitignored）
- **文件名规范**：标题里**禁用全角「：」「／」和半角 `/ \ : * ? " < > |`**；
  冒号改「 · 」或「 - 」，斜杠改「／→ · 」。原因：全角冒号会让预览面板打不开文件。
  例：`OpenAI 把 Pro 200 的 Codex 额度砍半 - 10 月 30 日起 20 倍变 10 倍.html`
- 预览：`browser.preview` 打开成品；万一文件名仍带全角字符打不开，复制 ASCII 副本到 `.tmp-preview\`：
  `Copy-Item "<成品>" "E:\dong-skill\.tmp-preview\<slug>.html"`（交付的仍是原文件）
- 交付话术固定三句：① 浏览器打开成品，按需切换写作风格 → ② 点「复制到公众号」复制当前版 → ③ 公众号编辑器新建图文后粘贴
- 结尾写「默认风格 = 实际口吻名」。

### 7.1 信源台账（每天必写一份）

写到 `E:\dong-skill\docs\sources\<date>.md`（**入库**，不跟 `generated/` 一起被清），
一条一行：**哪个结论 / 哪张图 → 来自哪个 URL 的哪一块**。
作用有三个：复核数字；页面改版后按"位置"快速找回；换机器的人能接着用同一批信源。
不写台账 = 这一步没做完。

| 用于 | 结论 / 数字 | 来源 URL | 页面位置 |
|---|---|---|---|
| 例：图 2 | Terminal-Bench 2.1 = 80.9 | `https://huggingface.co/<org>/<model>` | 模型卡上部 benchmark 表 |
| 例：正文 | Pro 200 10/30 起 10× | `https://help.openai.com/en/articles/...` | 「About ChatGPT Pro tiers」额度段 |

写台账时顺手记下**抓不到的东西**（登录墙、403、已删除），免得第二天重复踩。
首份实例：`docs/sources/2026-10-26.md`。

---

## 8. 已知坑清单

| 坑 | 现象 | 处理 |
|---|---|---|
| X 屏蔽 headless | `ERR_HTTP_RESPONSE_CODE_FAILURE` | 传 `--user-agent` 普通 Chrome UA |
| `browser.*` 连不上 X | `ERR_CONNECTION_CLOSED` / `ERR_TIMED_OUT` | 改用本机 Chrome 脚本截图 |
| explore/news 要登录 | 跳到「看看正在发生什么」登录页 | 用 websearch 复现头条，再抓具体推文 |
| 并行注入 | 成品残留 `{{IMG_*}}` | 注入 + 包装 + 删除必须一条命令串行 |
| GBK 控制台 | `UnicodeEncodeError: '✗'` | 先 `$env:PYTHONIOENCODING='utf-8'` |
| 全角文件名 | 预览面板打不开 | ASCII 副本预览，交付仍是原文件 |
| 大图体积 | 单文件 1–3MB | 正常；公众号粘贴后会转存，别压到糊 |

---

## 9. "每天早上自动开始"

Agent 无法自行定时唤醒，但可以做到"一句话启动"：

- 用户在 OpenCode / Claude Code 里发一句 **`早报`** 或 **`按每日流程跑`**；
- Agent 立刻：选题 → 抓图 → 按 §1.2 写稿 → 排版 → 落盘 `E:\WX\<今天>\` → 预览 → 报交付清单。

可选（用户机器上做一次）：Windows 任务计划程序每天 08:30 打开编辑器并预建当天目录，
脚本见 `scripts/daily_prep.ps1`（只建目录、不生成内容）。
