# 贡献指南

感谢你帮忙让 **awesome-kling-4.5** 保持准确。

[English](CONTRIBUTING.md)

## 收什么

明确用 **Kling 4.5 / Kling 4.5 Preview** 做的，或与它直接相关的作品、教程、提示词、评测、对比和工具。

## 不收什么

- NSFW、仇恨或其他违规内容
- 把 Kling 4.0 或其他版本的作品当成 4.5
- 没有新增内容的纯转发或引用
- 别人帖子的搬运（请署名原作者，收原帖）
- 卡片上的播放标记，或 video.twimg.com 链接（从 GitHub 点开会报 Unauthorized）
- 在 README 里链接或致谢其他 awesome 列表、合集

## 怎么加条目

编辑 `data/works.jsonl`（一行一个 JSON 对象），或者运行：

    scripts/add-entry --title "..." --url "https://x.com/<user>/status/<id>" --author "<user>" \
      --author-url "https://x.com/<user>" --category cases-action \
      --description-en "..." --description-zh "..." --date 2026-12-16

然后重新生成页面：

    python3 scripts/build_readme.py

README.md、README.zh-CN.md 和 works/ 下的页面都是脚本生成的，不要手改；CI 会跑 `python3 scripts/build_readme.py --check`。

## 字段

必填：id、title、url、author_handle、author_url、category、description_en、date（YYYY-MM-DD）、kind。

建议：title_zh 和 description_zh 用真正的中文写，不要照抄英文，也不要直接截原帖开头。

可选：url_zh、prompt（只放作者公开的提示词原文，不改写）、preview（原链接的 https 静态图片，比如 pbs.twimg.com）、demo_url、likes。

分类：official, tutorials, prompts, cases-action, cases-animation, cases-cinematic, cases-music, cases-creative, limits, reviews-comparisons, tools-platforms, community。「提示词」页会列出所有带提示词原文的条目。

## 核实

自己打开原链接确认。X 帖子用 https://x.com/<user>/status/<id> 格式。署名原作者。不编造数据、引语或链接。

## 许可

提交即表示你同意目录文本以 CC0 发布；被链接的作品版权仍归原作者。
