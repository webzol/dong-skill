# 国产AI模型库

这是一个**独立风格库**。只有用户当场指定用本库时才对照，不要默认套到所有国产模型（国模）稿上。

- 库名必须叫「国产AI模型库」。
- 只有用户当场指定用本库时才对照。用户没点名时，即使题材是国产模型、国产 Agent 或国产工具，也不要自动套用本库。
- 存放位置与主风格库并列：`engine-wx/references/国产AI模型库/`。
- **不要**把本库文章追加进 `writing-style-corpus/`、`writing-style.md` 语料表、`writing-style-samples.md` 或主库 `STYLE-NOTES.md` 正文。
- 写稿时只取开篇 8–12 段学节奏，不要把范文全文塞进提示词。
- 文件格式与主库一致：每篇一组 `*-body.txt`、`*-content.html`、`*-style.json`，放在本库 `corpus/` 下。

入库时间：2026-11-29 19:55:46 Asia/Shanghai。正文以 curl 抓到的微信公众号页面为准（第 5 篇 WebFetch 遇到验证页，改用 curl 读全）。

## 文章一览

| slug | 公众号 | 作者 | 发布时间（Asia/Shanghai） | 标题 | 原链 |
|---|---|---|---|---|---|
| `国产-九歌乐享-一分钟设置让WorkBuddy聪明百倍` | 九歌乐享 | 九歌 | 2026-11-20 20:42:00 Asia/Shanghai | 1分钟简单设置3个功能，立刻让WorkBuddy聪明百倍 | https://mp.weixin.qq.com/s/HevYEBkFwVr0FPxnMNKTiQ |
| `国产-悦来爱折腾-三个PPT-Skill实现PPT自由` | 悦来爱折腾 | 悦来 | 2026-11-29 13:32:23 Asia/Shanghai | 这 3个神级 Skill，让我实现 PPT 自由，WorkBuddy、豆包工作都能用（附详细教程） | https://mp.weixin.qq.com/s/westFer42T6pj-yFNI8WRA |
| `国产-WorkBuddy每日精选-WorkBuddy可替你给微信好友回消息` | Work-Buddy每日精选 | Work-Buddy每日精选 | 2026-11-27 19:16:40 Asia/Shanghai | 重磅更新：WorkBuddy 可以替你给微信好友回消息了！ | https://mp.weixin.qq.com/s/RQYOGZYfZeg51bJcUWZ54g |
| `国产-产品笔记-腾讯WorkRally视频Agent实测` | 产品笔记 | 三哥 | 2026-11-29 18:08:25 Asia/Shanghai | 腾讯新产品WorkRally上线，一个专做视频的Agent，实测被吓到 | https://mp.weixin.qq.com/s/Nxyfm-v_wL4Skzvq35_X8A |
| `国产-产品笔记-WorkBuddy大更新插件与快速问答` | 产品笔记 | 三哥 | 2026-11-28 23:10:43 Asia/Shanghai | WorkBuddy大更新，新增插件、快速问答多个功能 | https://mp.weixin.qq.com/s/kWB_OFXEe9n7ODwvYv9DlA |

## 目录说明

- `index.md`：本说明与一览表
- `STYLE-NOTES.md`：五篇的共同写法与分篇差异，供选题后对照
- `writing-style-samples.md`：每篇只摘开篇 8–12 段
- `corpus/`：各篇原文正文、微信正文 HTML、风格摘要

## 怎么用

1. 只有用户当场指定用本库时才用。用户没点名时，即使是国产模型 / 国产 Agent / 国产工具稿，也不要自动套用本库。
2. 读 `STYLE-NOTES.md` 选最贴近的一到两篇。
3. 只把对应 `writing-style-samples.md` 小节和 `*-style.json` 里的节奏说明注入写稿提示，不要整篇粘贴 `*-body.txt`。
