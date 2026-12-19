# AGENTS.md — WXSkill 微信公众号排版 Skill

本仓库是**一个可安装的 Agent Skill**（开放 Agent Skills 标准），仓库根即 skill 包。
作用：把文章草稿排版成微信公众平台「可直接粘贴」的科技感 / 简约风 HTML。

## 这是什么

- `SKILL.md` —— skill 主指令（`name: wechat-typesetting` / `description` 触发词）。任何读到本目录的
  AI 工具（Codex、Cursor、Claude Code、Gemini CLI、Copilot、Windsurf…）都可以把本项目当成技能用。
- `templates/` —— 版式骨架：`minimal-tech` / `cyber-card` / `terminal-code` / `hud`。
- `themes/` —— 色调色板：`themes.json` 注册表 + `minimal-light` / `minimal-dark` / `tech-blue` / `cyber-green` / `neon-purple`。
- `references/` —— `wechat-compat.md`（微信编辑器兼容性铁律）+ `components.md`（可复用版式块）+ `writing-style.md`（写作风格库）+ `writing-style-samples.md` + `writing-style-corpus/`（范文语料）+ `tea-knowledge.md`（茶知识写作与核验）。
- `examples/` —— 一段示例草稿，拿来跑一遍。
- `preview/` —— 5 主题 × 4 模板共 20 种组合的预览画廊（浏览器打开对比）。

## 作为 Agent 的用法

若你是一个正在编辑公众号文章的 AI 工具：

1. 读 `SKILL.md`，按其工作流执行（读懂草稿 → 选模板+主题 → 生成内联样式、约 677px 宽、无 flex/grid 的 HTML）。
2. 每个模板/主题的具体骨架与色值读取对应文件，**不要臆造**。
3. 生成前务必看 `references/wechat-compat.md`，输出内联样式 HTML，禁 flex/grid/var()/伪元素/外部样式表。

## 写作风格（写正文前必读）

写改稿先读 ../gzh-article.md，排版前逐版执行 ../humanizer-gzh-zh/SKILL.md。

只要任务不只是「照排已定稿的草稿」，而是要**写 / 改正文**，先读 `references/writing-style.md`：

- `writing-style.md` —— §1 共用配方 + §2 题材选腔+ §3 各腔细则；
- `writing-style-samples.md` —— 开篇样例，学节奏、不整篇模仿；
- `writing-style-corpus/` —— 范文语料（`*-body.txt` 正文、`*-style.json` 字号/颜色/结构摘要）。

硬约束：标题爆点前置；开篇不写日期、不放灰字导语块；小标题**结论式短句，不用问句**；官方 / 媒体 / 社区口径分开标；收尾一句判断后停，不写「所以问题来了」。**与 `SKILL.md` / `DAILY_NEWS_WORKFLOW.md` 旧口径冲突时，以 `writing-style.md` 为准。**

若你是用户来安装这个 skill，请直接看 `README.md` 即最简安装路径。

## 每日热点写作（固定流程，跨模型通用）

当用户说 **`早报` / `今天的热点` / `每日 3 篇` / `按每日流程跑`**，或直接贴 X「Today's News」截图时：

1. 读 `DAILY_NEWS_WORKFLOW.md`，严格按里面 9 个环节执行；
2. 按 §1.2 选题，默认双风格。
3. 配图必须**内嵌在对应正文位置**（`components.md` §13 样式），**图下不加任何文字**；
   按正文栏宽和手机宽度查看含翻译、底衬的成图。短卡、多行文字和稍长图直接展示，只有过长、妨碍阅读的图才用 §13c 滑动框。已有渐变底不重复包裹。
4. 图片获取用 `scripts/xshot.ps1`（Chrome headless + 普通 UA）→ `scripts/bands.py` 探内容块边界 → `scripts/crop.py` 裁；
   各站截图参数、裁剪坐标、落点约定见 `DAILY_NEWS_WORKFLOW.md` §3.5 / §3.6，**不要**用 `browser.*` 去开 x.com（连不上）；
5. 组装时逐版注入和检查，再用 `engine-design/scripts/wrap_preview.py --article` 一次打包同稿各版，参数见每日流程 §6；
6. 落盘 `E:\WX\<YYYY-MM-DD>\`，并在 `generated/<date>/` 留一份备份；
7. 写信源台账 `docs/sources/<date>.md`（结论/配图 ← URL + 页面位置），格式见 §7.1；
8. 交付三句用法，提示成品里切换后复制当前版，结尾标出默认写作风格；
9. **铁律**：每次改完立刻 `git add -A` → `commit` → `push`，回复报 commit 短号，工作区不留未提交改动。

细节、坑位与命令示例都在 `DAILY_NEWS_WORKFLOW.md`，不要凭记忆简化。

## 茶类内容（自动调用）

**只要涉及茶**（茶知识 / 茶文化 / 茶器 / 茶史 / 茶席 / 冲泡 / 存茶 / 茶单），不必等指令，
直接用茶模板 + 主题 `tea-atelier`。显式指令：**`茶模型`** 或 `/chamo`。

- 茶知识 → `tea-notes`（风味/参数），时间或节气 → `tea-almanac`；
- 茶文化 → `tea-culture`（茶史/茶礼），公案或随笔 → `tea-scroll`；
- 茶器 → `tea-ware`（多器对比），单件拆解 → `tea-catalog`；
- 没说方向先问一句「茶知识、茶文化，还是茶器？」，别猜。
- 茶知识写作与审稿先读 `references/tea-knowledge.md`；维护技能不自动写稿。
- 完整流程见 `../commands/chamo.md`；骨架在 `templates/`，主题在 `themes/tea-atelier.json`。
- 茶稿守同一套硬规则：不放 h1、不放灰字导语、图注可选（§13a）、无边框圆角、文末仅加渐变线（§8b）、base64 单文件。

**生效条件**：本目录不在工作区时规则不会自动读入（需 `install.ps1` 装成 skill，或把路径告诉 AI）；
在本仓库里被唤醒但用户没给具体任务时，先问一句「跑今天的早报，还是排版某篇稿子？」。

- 正文通常两端对齐，含长英文名称的段落和英文段落左对齐。
- **字体名不加引号**（2026-11-25）：`font-family:Songti SC,STSong,SimSun,serif`。style 里出现 `'` 时，
  Muse / 公众号草稿箱 API 会清空整条 style，排版整体塌掉（手动粘贴看不出来）。`inject_images.py` /
  `wrap_preview.py` 已自动清理，`validate_gzh_html.py` 见到即报 ERROR。
