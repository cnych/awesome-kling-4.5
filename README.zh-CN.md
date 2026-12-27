# Awesome Kling 4.5

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.zh-CN.md)
[![Last commit](https://img.shields.io/github/last-commit/cnych/awesome-kling-4.5)](https://github.com/cnych/awesome-kling-4.5/commits/main)

精选可灵 Kling 4.5（Kling 4.5 Preview）的作品、提示词、教程、评测和工具，中英双语同步维护。每条都链到原帖并署名原作者。

[English](README.md) · **简体中文**

<a id="contents"></a>

## 目录

- [可灵 4.5 是什么](#what-is-kling-4-5)
- [条目格式](#entry-format)
- [热门案例](#showcase)
  - [热门案例：动作与大场面](#cases-action)
  - [热门案例：动漫与动画](#cases-animation)
  - [热门案例：电影感叙事](#cases-cinematic)
  - [热门案例：音乐与口型](#cases-music)
  - [热门案例：文字、风格与创意](#cases-creative)
- [官方资源](#official)
- [教程与工作流](#tutorials)
- [提示词](#prompts)
- [局限与观察](#limits)
- [评测、榜单与对比](#reviews-comparisons)
- [API、平台与工具](#tools-platforms)
- [新闻与社区](#community)
- [如何调用](#how-to-call)
- [贡献](#contributing)
- [许可证](#license)

<a id="what-is-kling-4-5"></a>

## 可灵 4.5 是什么

Kling 4.5 Preview 是可灵 AI 下一代视频模型（即将推出的 Kling 4.5 旗舰版）的预览版。可灵在 [2026 年 12 月 14 日发布](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)，先向订阅用户开放。

- **时长：** 单次生成 3 到 45 秒视频，可带对白、音乐和音效。
- **输入：** 支持文生视频，也支持用首帧（可选尾帧）做图生视频。
- **草稿模式：** 先出 480p 草稿，满意的那条再出 1080p 成片。
- **提示词：** 最长约 16000 tokens，可以把镜头顺序、时间码、动作和声音写得很细。
- **在哪用：** 可灵网页端和桌面端，也支持 MCP、CLI 和插件。API 目前只对部分企业和开发者开放。

本列表只收 Kling 4.5 / Kling 4.5 Preview 的内容。Kling 4.0 及更早版本的作品不收，除非它是某条 4.5 测试里的对照组。

<a id="entry-format"></a>

## 条目格式

每张卡片有原链接的静态缩略图、标题、中英文说明、作者、原帖链接和日期。作者公开了提示词的，卡片里有可展开的「提示词」。缩略图链到原帖，不直链视频文件。页面用三列表格排版。完整规则见 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。

<a id="showcase"></a>

## 热门案例

能直接打开观看的可灵 4.5 作品。每个分类先列一批，完整列表在单独的页面。

<a id="cases-action"></a>

### 热门案例：动作与大场面

打斗、追逐、怪兽和战争等大动作场面。 这里先列 9 条，共 45 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-monster-attack-in-one-continuous-45-second-shot-59742484"></a>
<a href="https://x.com/Kling_ai/status/2132628290359742484"><img src="assets/previews/x-monster-attack-in-one-continuous-45-second-shot-59742484.gif" width="240" alt="怪兽袭城：一镜到底 45 秒"></a><br>
<b><a href="https://x.com/Kling_ai/status/2132628290359742484">怪兽袭城：一镜到底 45 秒</a></b><br>
官方演示的怪兽袭城打斗：所有动作、反击和反应都在一次生成的 45 秒连续镜头里完成，没有切场。<br>
<sub>Kling's city-monster fight: every move, counterattack and reaction in a single 45-second generation with no scene change.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132628290359742484">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-gogeta-vs-luffy-zoro-and-sanji-84369602"></a>
<a href="https://x.com/Mirag_Azahar/status/2133708179284369602"><img src="assets/previews/x-gogeta-vs-luffy-zoro-and-sanji-84369602.gif" width="240" alt="悟吉塔对战路飞、索隆与山治"></a><br>
<b><a href="https://x.com/Mirag_Azahar/status/2133708179284369602">悟吉塔对战路飞、索隆与山治</a></b><br>
使用 Kling 4.5 Preview 制作的悟吉塔对战路飞、索隆与山治的打斗视频。<br>
<sub>A Kling 4.5 Preview fight video pitting Gogeta against Luffy, Zoro and Sanji.</sub><br>
<a href="https://x.com/Mirag_Azahar">@Mirag_Azahar</a>
<br><a href="https://x.com/Mirag_Azahar/status/2133708179284369602">原帖</a> · 2026-12-17
</td>
<td width="33%" valign="top">
<a id="x-wolverine-vs-hulk-fight-in-a-mountain-valley-made-with-kling-4-5-previ-45622218"></a>
<a href="https://x.com/JuanCarlos69388/status/2135157771045622218"><img src="assets/previews/x-wolverine-vs-hulk-fight-in-a-mountain-valley-made-with-kling-4-5-previ-45622218.gif" width="240" alt="山谷里的金刚狼对战绿巨人，用 Kling 4.5 Preview 制作"></a><br>
<b><a href="https://x.com/JuanCarlos69388/status/2135157771045622218">山谷里的金刚狼对战绿巨人，用 Kling 4.5 Preview 制作</a></b><br>
一段画风偏厚涂的打斗，帖文写明 Wolverine Vs. Hulk，并标注 Kling 4.5 Preview。画面里金刚狼站在山间废墟营地，随后伸爪攀崖，绿巨人从坑里站起。<br>
<sub>A painterly fight labeled Wolverine vs. Hulk and Kling 4.5 Preview. Frames show Wolverine standing in a ruined mountain camp, climbing a cliff with claws out, and Hulk rising from…</sub><br>
<a href="https://x.com/JuanCarlos69388">@JuanCarlos69388</a>
<br><a href="https://x.com/JuanCarlos69388/status/2135157771045622218">原帖</a> · 2026-12-21
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-anakin-vs-obi-wan-duel-04779446"></a>
<a href="https://x.com/YapayZekaSerisi/status/2132858958704779446"><img src="assets/previews/x-anakin-vs-obi-wan-duel-04779446.gif" width="240" alt="安纳金对欧比旺：光剑对决"></a><br>
<b><a href="https://x.com/YapayZekaSerisi/status/2132858958704779446">安纳金对欧比旺：光剑对决</a></b><br>
用可灵 4.5 Preview 做的安纳金与欧比旺对决，作者重点称赞角色一致性、动作自然和电影感运镜。<br>
<sub>A Star Wars-style Anakin vs Obi-Wan duel made with Kling 4.5 Preview; the author highlights character consistency, natural movement and cinematic camera work.</sub><br>
<a href="https://x.com/YapayZekaSerisi">@YapayZekaSerisi</a>
<br><a href="https://x.com/YapayZekaSerisi/status/2132858958704779446">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-rogue-versus-blackheart-fight-71278569"></a>
<a href="https://x.com/Juanpixel71988/status/2135881861071278569"><img src="assets/previews/x-rogue-versus-blackheart-fight-71278569.gif" width="240" alt="罗刹女对战黑心魔"></a><br>
<b><a href="https://x.com/Juanpixel71988/status/2135881861071278569">罗刹女对战黑心魔</a></b><br>
作者称在 CapCut 里用 Kling 4.5 做的罗刹女对黑心魔粉丝向打斗。开场是罗刹女的侧面特写。<br>
<sub>A fan-made Rogue versus Blackheart fight the author says was made with Kling 4.5 in CapCut. The opening frame is a close profile of Rogue.</sub><br>
<a href="https://x.com/Juanpixel71988">@Juanpixel71988</a>
<br><a href="https://x.com/Juanpixel71988/status/2135881861071278569">原帖</a> · 2026-12-23
</td>
<td width="33%" valign="top">
<a id="x-football-close-up-into-a-wide-tracking-shot-41259105"></a>
<a href="https://x.com/Professor_134/status/2131652339241259105"><img src="assets/previews/x-football-close-up-into-a-wide-tracking-shot-41259105.gif" width="240" alt="足球：从特写切到大范围跟拍"></a><br>
<b><a href="https://x.com/Professor_134/status/2131652339241259105">足球：从特写切到大范围跟拍</a></b><br>
画面从紧凑特写直接转入沿球场的高速全景跟拍，作者拿镜头控制和 Seedance 2.5 作比。<br>
<sub>The clip goes from a tight close-up into a fast wide tracking shot down the pitch; the author compares the camera control to Seedance 2.5.</sub><br>
<a href="https://x.com/Professor_134">@Professor_134</a>
<br><a href="https://x.com/Professor_134/status/2131652339241259105">原帖</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-desert-hunter-facing-a-sand-beast-96326261"></a>
<a href="https://x.com/ojiji2025/status/2136610742296326261"><img src="assets/previews/x-desert-hunter-facing-a-sand-beast-96326261.gif" width="240" alt="沙漠猎人对上沙尘巨兽"></a><br>
<b><a href="https://x.com/ojiji2025/status/2136610742296326261">沙漠猎人对上沙尘巨兽</a></b><br>
作者称用 Kling 4.5 Preview 制作的沙漠对决。画面里披风猎人举枪对准巨大的沙色巨兽，巨兽从身边冲过，随后猎人跪地、把武器插入沙中。<br>
<sub>A desert fight the author says was made with Kling 4.5 Preview. Frames show a cloaked hunter aiming a rifle at a huge sand-colored beast, the beast charging past, and the hunter k…</sub><br>
<a href="https://x.com/ojiji2025">@ojiji2025</a>
<br><a href="https://x.com/ojiji2025/status/2136610742296326261">原帖</a> · 2026-12-25
</td>
<td width="33%" valign="top">
<a id="x-god-of-war-vs-jormungandr-made-with-kling-4-5-56729456"></a>
<a href="https://x.com/hajimiFanTing/status/2134299512256729456"><img src="assets/previews/x-god-of-war-vs-jormungandr-made-with-kling-4-5-56729456.gif" width="240" alt="战神对战耶梦加得，由可灵 4.5 制作"></a><br>
<b><a href="https://x.com/hajimiFanTing/status/2134299512256729456">战神对战耶梦加得，由可灵 4.5 制作</a></b><br>
战神与耶梦加得对战的视频，作者注明由可灵 4.5 制作。<br>
<sub>A fight between the God of War and Jörmungandr, credited by the author as made with Kling 4.5.</sub><br>
<a href="https://x.com/hajimiFanTing">@hajimiFanTing</a>
<br><a href="https://x.com/hajimiFanTing/status/2134299512256729456">原帖</a> · 2026-12-19
</td>
<td width="33%" valign="top">
<a id="x-vertical-action-cam-one-take-48523365"></a>
<a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365"><img src="assets/previews/x-vertical-action-cam-one-take-48523365.gif" width="240" alt="竖屏运动相机视角一镜到底"></a><br>
<b><a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365">竖屏运动相机视角一镜到底</a></b><br>
竖屏 9:16、按真实速度拍的 45 秒连续镜头，作者在回复里贴出完整提示词。<br>
<sub>A 45-second 9:16 continuous take at real-time speed. The author posts the full prompt in the replies.</sub><br>
<a href="https://x.com/seiiiiiiiiiiru">@seiiiiiiiiiiru</a>
<br><a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-vertical-action-cam-one-take-48523365">提示词全文</a>
</td>
</tr>
</table>

[全部 45 条](works/cases-action.zh-CN.md)

<a id="cases-animation"></a>

### 热门案例：动漫与动画

动漫、2D、定格和风格化动画。 这里先列 9 条，共 129 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-line-art-character-keeps-its-style-while-acting-59393914"></a>
<a href="https://x.com/nbykos/status/2131285748259393914"><img src="assets/previews/x-line-art-character-keeps-its-style-while-acting-59393914.gif" width="240" alt="线稿角色保持画风、表情细腻"></a><br>
<b><a href="https://x.com/nbykos/status/2131285748259393914">线稿角色保持画风、表情细腻</a></b><br>
nbykos 的片段里，简洁线稿风格始终没走样，角色表情一点点细腻变化。<br>
<sub>nbykos's clip keeps a simple line-art style intact while the character's expressions shift in small steps.</sub><br>
<a href="https://x.com/nbykos">@nbykos</a>
<br><a href="https://x.com/nbykos/status/2131285748259393914">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-one-punch-man-s3-garou-slide-redone-from-a-text-prompt-26292538"></a>
<a href="https://x.com/Ezjie2/status/2132835691126292538"><img src="assets/previews/x-one-punch-man-s3-garou-slide-redone-from-a-text-prompt-26292538.gif" width="240" alt="一拳超人第三季饿狼名场面：纯文字提示词重做"></a><br>
<b><a href="https://x.com/Ezjie2/status/2132835691126292538">一拳超人第三季饿狼名场面：纯文字提示词重做</a></b><br>
把一拳超人第三季饿狼那段动画和可灵 4.5 重做版左右对比；只用文字提示词，不传参考图，一次生成 45 秒。<br>
<sub>Side-by-side of the anime's Garou slide scene and a Kling 4.5 remake made from a text prompt only, with no reference images, in one 45-second generation.</sub><br>
<a href="https://x.com/Ezjie2">@Ezjie2</a>
<br><a href="https://x.com/Ezjie2/status/2132835691126292538">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-goku-dbaf-vs-beerus-dragon-ball-animation-20824929"></a>
<a href="https://x.com/tortu_le/status/2133194238120824929"><img src="assets/previews/x-goku-dbaf-vs-beerus-dragon-ball-animation-20824929.gif" width="240" alt="悟空（DBAF）对决比鲁斯：龙珠风 AI 动画"></a><br>
<b><a href="https://x.com/tortu_le/status/2133194238120824929">悟空（DBAF）对决比鲁斯：龙珠风 AI 动画</a></b><br>
用可灵 4.5 Preview 制作的龙珠同人动画，呈现 DBAF 悟空与比鲁斯的高燃对决。<br>
<sub>High-energy Dragon Ball fan animation pitting DBAF Goku against Beerus, made with Kling 4.5 Preview.</sub><br>
<a href="https://x.com/tortu_le">@tortu_le</a>
<br><a href="https://x.com/tortu_le/status/2133194238120824929">原帖</a> · 2026-12-16
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-an-eye-for-a-hawk-45s-fight-sakuga-98362262"></a>
<a href="https://x.com/Skyebrows/status/2133264283098362262"><img src="assets/previews/x-an-eye-for-a-hawk-45s-fight-sakuga-98362262.gif" width="240" alt="《An Eye for a Hawk》：45 秒手绘风战斗作画"></a><br>
<b><a href="https://x.com/Skyebrows/status/2133264283098362262">《An Eye for a Hawk》：45 秒手绘风战斗作画</a></b><br>
用可灵 4.5 生成的 45 秒剧场版日式手绘打斗作画，作者在回复中公开了约 1.37 万字的完整长提示词。<br>
<sub>45-second theatrical Japanese fight sakuga made with Kling 4.5; the author published the full ~13.7k-character prompt in the reply thread.</sub><br>
<a href="https://x.com/Skyebrows">@Skyebrows</a>
<br><a href="https://x.com/Skyebrows/status/2133264283098362262">原帖</a> · 2026-12-16
</td>
<td width="33%" valign="top">
<a id="x-modulo-yuji-itadori-vs-prime-gojo-made-with-gpt-6-3-astra-and-kling-4-10284216"></a>
<a href="https://x.com/AyomipoOduntan/status/2134813661210284216"><img src="assets/previews/x-modulo-yuji-itadori-vs-prime-gojo-made-with-gpt-6-3-astra-and-kling-4-10284216.gif" width="240" alt="GPT 6.3 Astra 与可灵 4.5 制作的模块虎杖悠仁对战全盛五条悟"></a><br>
<b><a href="https://x.com/AyomipoOduntan/status/2134813661210284216">GPT 6.3 Astra 与可灵 4.5 制作的模块虎杖悠仁对战全盛五条悟</a></b><br>
《咒术回战》同人动画：模块虎杖悠仁对上全盛时期的五条悟。帖文标注 GPT 6.3 Astra 与 Kling 4.5。画面里两人对峙，随后五条悟抬手卷入回旋力场，再爆出红白冲击。<br>
<sub>A Jujutsu Kaisen fan animation of Modulo Yuji Itadori facing Prime Gojo. The post credits GPT 6.3 Astra and Kling 4.5. Frames show the two facing off, then Gojo raising a hand int…</sub><br>
<a href="https://x.com/AyomipoOduntan">@AyomipoOduntan</a>
<br><a href="https://x.com/AyomipoOduntan/status/2134813661210284216">原帖</a> · 2026-12-21
</td>
<td width="33%" valign="top">
<a id="x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027"></a>
<a href="https://x.com/pt5films/status/2132859394400383027"><img src="assets/previews/x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027.gif" width="240" alt="芬国昐对决魔苟斯：一次生成 39 个镜头"></a><br>
<b><a href="https://x.com/pt5films/status/2132859394400383027">芬国昐对决魔苟斯：一次生成 39 个镜头</a></b><br>
用水墨动漫风格演绎托尔金笔下的决斗：一次生成 45 秒、39 个镜头。作者在串里讲了首尾帧的思路并给出完整提示词。<br>
<sub>An ink-style anime take on Tolkien's duel: 45 seconds and 39 cuts from one generation, with a thread on start/end frames and the full prompt.</sub><br>
<a href="https://x.com/pt5films">@pt5films</a>
<br><a href="https://x.com/pt5films/status/2132859394400383027">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027">提示词全文</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-saitama-vs-orochi-remade-in-one-45s-generation-51755053"></a>
<a href="https://x.com/Ezjie2/status/2132918914451755053"><img src="assets/previews/x-saitama-vs-orochi-remade-in-one-45s-generation-51755053.gif" width="240" alt="琦玉大战大蛇：一次 45 秒生成的重制版"></a><br>
<b><a href="https://x.com/Ezjie2/status/2132918914451755053">琦玉大战大蛇：一次 45 秒生成的重制版</a></b><br>
一拳超人第三季结局琦玉对大蛇的粉丝重制版，与原片并排对比。只用文字提示词，没有上传帧或片段，一次生成 45 秒。<br>
<sub>Fan remake of the One Punch Man S3 finale fight, Saitama vs Orochi, shown next to the original. Text prompt only, no frames or clips uploaded, one 45-second generation.</sub><br>
<a href="https://x.com/Ezjie2">@Ezjie2</a>
<br><a href="https://x.com/Ezjie2/status/2132918914451755053">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-ryu-versus-yujiro-hanma-23756662"></a>
<a href="https://x.com/JuanCarlos69388/status/2135914667423756662"><img src="assets/previews/x-ryu-versus-yujiro-hanma-23756662.gif" width="240" alt="隆对战范马勇次郎"></a><br>
<b><a href="https://x.com/JuanCarlos69388/status/2135914667423756662">隆对战范马勇次郎</a></b><br>
《街头霸王》的隆在竞技场对上范马勇次郎的动画打斗，帖文标注 Kling 4.5 Preview。开场两人在开裂的石地上对峙。<br>
<sub>An anime fight of Ryu from Street Fighter against Yujiro Hanma in a stadium arena, labeled Kling 4.5 Preview. The opening frame shows the two facing off on cracked stone.</sub><br>
<a href="https://x.com/JuanCarlos69388">@JuanCarlos69388</a>
<br><a href="https://x.com/JuanCarlos69388/status/2135914667423756662">原帖</a> · 2026-12-24
</td>
<td width="33%" valign="top">
<a id="x-toji-fushiguro-vs-jogo-a-jujutsu-kaisen-animation-made-with-kling-4-5-39821708"></a>
<a href="https://x.com/YaseenK7212/status/2134789415939821708"><img src="assets/previews/x-toji-fushiguro-vs-jogo-a-jujutsu-kaisen-animation-made-with-kling-4-5-39821708.gif" width="240" alt="伏黑甚尔对战漏瑚：《咒术回战》动画，用可灵 4.5 Preview 制作"></a><br>
<b><a href="https://x.com/YaseenK7212/status/2134789415939821708">伏黑甚尔对战漏瑚：《咒术回战》动画，用可灵 4.5 Preview 制作</a></b><br>
约三分钟的《咒术回战》动画，伏黑甚尔对战漏瑚，帖文写明 Kling 4.5 Preview。开场是甚尔持刀的背影，后面出现裂开的白色面具和近身交锋。<br>
<sub>A roughly three-minute Jujutsu Kaisen animation of Toji Fushiguro against Jogo, posted as Kling 4.5 Preview. The opening frame shows Toji from behind with a blade; later frames sh…</sub><br>
<a href="https://x.com/YaseenK7212">@YaseenK7212</a>
<br><a href="https://x.com/YaseenK7212/status/2134789415939821708">原帖</a> · 2026-12-20
</td>
</tr>
</table>

[全部 129 条](works/cases-animation.zh-CN.md)

<a id="cases-cinematic"></a>

### 热门案例：电影感叙事

短片、对白戏、预告片和一镜到底的叙事。 这里先列 9 条，共 49 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-chinese-creator-following-intent-then-going-further-16296730"></a>
<a href="https://x.com/niulaibaola/status/2132334738216296730"><img src="assets/previews/x-chinese-creator-following-intent-then-going-further-16296730.gif" width="240" alt="中文创作者：听懂意图，还能多给一点"></a><br>
<b><a href="https://x.com/niulaibaola/status/2132334738216296730">中文创作者：听懂意图，还能多给一点</a></b><br>
作者认为 4.5 Preview 不只听话，还会在镜头调度、动作设计和视觉上给出超出预期的发挥。<br>
<sub>The author says 4.5 Preview not only follows the prompt but adds its own ideas in blocking, action design and visuals.</sub><br>
<a href="https://x.com/niulaibaola">@niulaibaola</a>
<br><a href="https://x.com/niulaibaola/status/2132334738216296730">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="x-static-shock-live-action-one-take-bank-robbery-12022541"></a>
<a href="https://x.com/IssaCheckmate/status/2136152340512022541"><img src="assets/previews/x-static-shock-live-action-one-take-bank-robbery-12022541.gif" width="240" alt="静电侠真人风格一镜到底银行抢劫"></a><br>
<b><a href="https://x.com/IssaCheckmate/status/2136152340512022541">静电侠真人风格一镜到底银行抢劫</a></b><br>
作者称自己做了一段静电侠真人风格场景：一镜到底，无人机从屋顶跟到银行抢劫现场，使用 Kling 4.5 Preview 制作。<br>
<sub>A live-action-style Static Shock scene the author says they made as one take, with a drone following him from the rooftops into a bank robbery, made with Kling 4.5 Preview.</sub><br>
<a href="https://x.com/IssaCheckmate">@IssaCheckmate</a>
<br><a href="https://x.com/IssaCheckmate/status/2136152340512022541">原帖</a> · 2026-12-24
</td>
<td width="33%" valign="top">
<a id="x-never-lose-your-color-07255190"></a>
<a href="https://x.com/koldo2k/status/2133701770807255190"><img src="assets/previews/x-never-lose-your-color-07255190.gif" width="240" alt="短片《Never lose your color》"></a><br>
<b><a href="https://x.com/koldo2k/status/2133701770807255190">短片《Never lose your color》</a></b><br>
使用 Midjourney V9 与 Kling 4.5 Preview 制作、关于为保留色彩而战斗的短片。<br>
<sub>A short made with Midjourney V9 and Kling 4.5 Preview about fighting to keep your color.</sub><br>
<a href="https://x.com/koldo2k">@koldo2k</a>
<br><a href="https://x.com/koldo2k/status/2133701770807255190">原帖</a> · 2026-12-17
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-fifty-second-sci-fi-horror-with-claude-and-kling-95869476"></a>
<a href="https://x.com/adilinthewild/status/2136590317595869476"><img src="assets/previews/x-fifty-second-sci-fi-horror-with-claude-and-kling-95869476.gif" width="240" alt="用 Claude 与 Higgsfield 上的 Kling 4.5 Preview 做的 50 秒科幻恐怖片"></a><br>
<b><a href="https://x.com/adilinthewild/status/2136590317595869476">用 Claude 与 Higgsfield 上的 Kling 4.5 Preview 做的 50 秒科幻恐怖片</a></b><br>
作者用 Claude Opus 5.6 和 Higgsfield 上的 Kling 4.5 Preview 做了一段 50 秒超写实科幻恐怖片，并列出 Higgsfield MCP、Higgsfield Soul Cinema，以及用 Claude 做镜头规划和提示词。<br>
<sub>The author made a 50-second ultra-realistic sci-fi horror clip with Claude Opus 5.6 and Higgsfield Kling 4.5 Preview, and lists Higgsfield MCP, Higgsfield Soul Cinema, and Claude…</sub><br>
<a href="https://x.com/adilinthewild">@adilinthewild</a>
<br><a href="https://x.com/adilinthewild/status/2136590317595869476">原帖</a> · 2026-12-25
</td>
<td width="33%" valign="top">
<a id="x-astronaut-before-a-vast-alien-organism-54768841"></a>
<a href="https://x.com/Alin_Reaper05/status/2131407100454768841"><img src="assets/previews/x-astronaut-before-a-vast-alien-organism-54768841.gif" width="240" alt="宇航员面对巨大的外星生物"></a><br>
<b><a href="https://x.com/Alin_Reaper05/status/2131407100454768841">宇航员面对巨大的外星生物</a></b><br>
科幻场景：地下洞穴里，一名宇航员独自面对巨大的外星生物。作者在回复里贴出了提示词。<br>
<sub>A sci-fi scene of a lone astronaut in a subterranean chamber; the author posts the prompt in the replies.</sub><br>
<a href="https://x.com/Alin_Reaper05">@Alin_Reaper05</a>
<br><a href="https://x.com/Alin_Reaper05/status/2131407100454768841">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-astronaut-before-a-vast-alien-organism-54768841">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-the-little-cat-who-saved-a-baby-42449289"></a>
<a href="https://x.com/HeyZoyaKhan/status/2131389333542449289"><img src="assets/previews/x-the-little-cat-who-saved-a-baby-42449289.gif" width="240" alt="小猫救婴儿"></a><br>
<b><a href="https://x.com/HeyZoyaKhan/status/2131389333542449289">小猫救婴儿</a></b><br>
抢先体验期做的小故事：一只小猫救了婴儿，展示角色表演和连续长镜头。<br>
<sub>A short story about a cat rescuing a baby, made during early access, showing character acting and continuous one-take scenes.</sub><br>
<a href="https://x.com/HeyZoyaKhan">@HeyZoyaKhan</a>
<br><a href="https://x.com/HeyZoyaKhan/status/2131389333542449289">原帖</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-welcome-to-steampunk-city-28092674"></a>
<a href="https://x.com/dvorahfr/status/2132812120828092674"><img src="assets/previews/x-welcome-to-steampunk-city-28092674.gif" width="240" alt="欢迎来到蒸汽朋克之城"></a><br>
<b><a href="https://x.com/dvorahfr/status/2132812120828092674">欢迎来到蒸汽朋克之城</a></b><br>
一条提示词生成的 45 秒文生视频，没有剪辑。<br>
<sub>45 seconds of text-to-video from one prompt, unedited.</sub><br>
<a href="https://x.com/dvorahfr">@dvorahfr</a>
<br><a href="https://x.com/dvorahfr/status/2132812120828092674">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-first-video-image-quality-and-emotion-32658042"></a>
<a href="https://x.com/MayorKingAI/status/2132224524632658042"><img src="assets/previews/x-first-video-image-quality-and-emotion-32658042.gif" width="240" alt="第一支作品：画质和情绪表达"></a><br>
<b><a href="https://x.com/MayorKingAI/status/2132224524632658042">第一支作品：画质和情绪表达</a></b><br>
MayorKingAI 的第一支 4.5 Preview 作品，他看重画质、对提示词的遵循和角色情绪的自然程度。<br>
<sub>MayorKingAI's first 4.5 Preview video; he points to image quality, prompt adherence and how naturally characters show emotion.</sub><br>
<a href="https://x.com/MayorKingAI">@MayorKingAI</a>
<br><a href="https://x.com/MayorKingAI/status/2132224524632658042">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182"></a>
<a href="https://x.com/umesh_ai/status/2131292990962549182"><img src="assets/previews/x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182.gif" width="240" alt="孩子、修枝剪和巨大的树影"></a><br>
<b><a href="https://x.com/umesh_ai/status/2131292990962549182">孩子、修枝剪和巨大的树影</a></b><br>
15 秒的诗意实验：孩子刚要剪小树苗的枝，巨大树影里对应的枝先掉了下来。提示词就在帖子里。<br>
<sub>A 15-second poetic experiment: cutting a sapling's branch makes its huge shadow lose a branch first. The prompt is in the post.</sub><br>
<a href="https://x.com/umesh_ai">@umesh_ai</a>
<br><a href="https://x.com/umesh_ai/status/2131292990962549182">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182">提示词全文</a>
</td>
</tr>
</table>

[全部 49 条](works/cases-cinematic.zh-CN.md)

<a id="cases-music"></a>

### 热门案例：音乐与口型

MV、唱歌和口型同步。 这里先列 9 条，共 12 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-s-o-d-a-a-native-45-second-music-video-49307525"></a>
<a href="https://x.com/Kling_ai/status/2132520998549307525"><img src="assets/previews/x-s-o-d-a-a-native-45-second-music-video-49307525.gif" width="240" alt="S-O-D-A：原生 45 秒 MV"></a><br>
<b><a href="https://x.com/Kling_ai/status/2132520998549307525">S-O-D-A：原生 45 秒 MV</a></b><br>
官方一次生成的 MV，音乐、多语种演唱、表演和口型同步都在这一条里。<br>
<sub>Kling's MV made in one generation, including the music, multilingual vocals, performance and lip sync.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132520998549307525">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-lip-sync-with-the-lyrics-written-into-the-prompt-83996543"></a>
<a href="https://x.com/miilesus/status/2131785424183996543"><img src="assets/previews/x-lip-sync-with-the-lyrics-written-into-the-prompt-83996543.gif" width="240" alt="把歌词写进提示词的对口型"></a><br>
<b><a href="https://x.com/miilesus/status/2131785424183996543">把歌词写进提示词的对口型</a></b><br>
图用 Midjourney V9，提示词用 GPT-6.3 Astra，视频用可灵 4.5 Preview；歌词直接写在提示词里。<br>
<sub>Image from Midjourney V9, prompt from GPT-6.3 Astra, video from Kling 4.5 Preview; the lyrics are in the prompt.</sub><br>
<a href="https://x.com/miilesus">@miilesus</a>
<br><a href="https://x.com/miilesus/status/2131785424183996543">原帖</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="x-testing-a-muse-mv-prompt-in-kling-4-5-with-a-pseudo-reference-to-video-37440427"></a>
<a href="https://x.com/Eris_Create_Lab/status/2134843343037440427"><img src="assets/previews/x-testing-a-muse-mv-prompt-in-kling-4-5-with-a-pseudo-reference-to-video-37440427.gif" width="240" alt="把 Muse 用的 MV 提示词拿到可灵 4.5 上试，并用伪参考生视频绕开限制"></a><br>
<b><a href="https://x.com/Eris_Create_Lab/status/2134843343037440427">把 Muse 用的 MV 提示词拿到可灵 4.5 上试，并用伪参考生视频绕开限制</a></b><br>
作者把原先给 Muse 写的 MV 提示词拿到 arub.ai 的可灵 4.5 上试。作者称可灵 4.5 不支持参考生视频，于是用伪参考生视频生成，再在剪辑里切掉首帧。帖文带有推荐码。<br>
<sub>The author reused an MV prompt written for Muse and ran it in Kling 4.5 on arub.ai. They say Kling 4.5 has no reference-to-video, so they used a pseudo reference-to-video pass and…</sub><br>
<a href="https://x.com/Eris_Create_Lab">@Eris_Create_Lab</a>
<br><a href="https://x.com/Eris_Create_Lab/status/2134843343037440427">原帖</a> · 2026-12-21
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-street-dance-music-video-68645842"></a>
<a href="https://x.com/thetripathi58/status/2131753198268645842"><img src="assets/previews/x-street-dance-music-video-68645842.gif" width="240" alt="街舞 MV"></a><br>
<b><a href="https://x.com/thetripathi58/status/2131753198268645842">街舞 MV</a></b><br>
街舞动作配合有节奏的运镜和顺滑转场。<br>
<sub>Street-dance moves with rhythmic camera movement and smooth transitions.</sub><br>
<a href="https://x.com/thetripathi58">@thetripathi58</a>
<br><a href="https://x.com/thetripathi58/status/2131753198268645842">原帖</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="x-lyrics-it-wrote-on-its-own-42965885"></a>
<a href="https://x.com/azed_ai/status/2131881714242965885"><img src="assets/previews/x-lyrics-it-wrote-on-its-own-42965885.gif" width="240" alt="没写歌词它也唱了"></a><br>
<b><a href="https://x.com/azed_ai/status/2131881714242965885">没写歌词它也唱了</a></b><br>
azed_ai 说片中的歌词并没有写在提示词里。<br>
<sub>azed_ai says the clip's song lyrics were not in the prompt.</sub><br>
<a href="https://x.com/azed_ai">@azed_ai</a>
<br><a href="https://x.com/azed_ai/status/2131881714242965885">原帖</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="x-mv-drooop-teaser-kling-4-5-suno-v6-1-03263668"></a>
<a href="https://x.com/minima_ai/status/2133215090103263668"><img src="assets/previews/x-mv-drooop-teaser-kling-4-5-suno-v6-1-03263668.gif" width="240" alt="音乐短片《DROOOP》预告：可灵 4.5 搭配 Suno V6.1"></a><br>
<b><a href="https://x.com/minima_ai/status/2133215090103263668">音乐短片《DROOOP》预告：可灵 4.5 搭配 Suno V6.1</a></b><br>
结合 GPT-6.3 Astra、Higgsfield 版可灵 4.5 与 Suno V6.1 制作的动画 MV 预告，作者称赞其动作流畅且提示词响应准确。<br>
<sub>Animated music video teaser pairing GPT-6.3 Astra, Kling 4.5 on Higgsfield, and Suno V6.1; the author highlights responsive animation and prompt adherence.</sub><br>
<a href="https://x.com/minima_ai">@minima_ai</a>
<br><a href="https://x.com/minima_ai/status/2133215090103263668">原帖</a> · 2026-12-16
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-30-second-clip-music-added-with-astra-and-yue-30103531"></a>
<a href="https://x.com/opener_ai/status/2132013361030103531"><img src="assets/previews/x-30-second-clip-music-added-with-astra-and-yue-30103531.gif" width="240" alt="30 秒片段，配乐用 Astra 和 YuE 补"></a><br>
<b><a href="https://x.com/opener_ai/status/2132013361030103531">30 秒片段，配乐用 Astra 和 YuE 补</a></b><br>
作者先用提示词生成 30 秒视频，再让 GPT-6.3 Astra 写配套音乐，用 ComfyUI 里的 YuE 生成音轨。<br>
<sub>The author generates a 30-second clip from a prompt, then asks GPT-6.3 Astra for matching music and renders it with YuE in ComfyUI.</sub><br>
<a href="https://x.com/opener_ai">@opener_ai</a>
<br><a href="https://x.com/opener_ai/status/2132013361030103531">原帖</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="x-music-video-remake-ring-pop-part-time-job-edition-using-kling-4-5-pre-75202770"></a>
<a href="https://x.com/QgnVmh/status/2135692500975202770"><img src="assets/previews/x-music-video-remake-ring-pop-part-time-job-edition-using-kling-4-5-pre-75202770.gif" width="240" alt="在 Krea 上用可灵 4.5 Preview 重制的 MV《Ring Pop》打工篇"></a><br>
<b><a href="https://x.com/QgnVmh/status/2135692500975202770">在 Krea 上用可灵 4.5 Preview 重制的 MV《Ring Pop》打工篇</a></b><br>
Krea 上线可灵 4.5 Preview 后，作者对旧 MV 做了重制。音乐来自 Suno，图像来自 Krea 2 与 GPT Image 2，并用 Real-ESRGAN 放大。开场是带晾衣绳和红色水箱的屋顶俯拍。<br>
<sub>A remake of the author's earlier music video after Kling 4.5 Preview arrived on Krea. Music is from Suno, images from Krea 2 and GPT Image 2, with Real-ESRGAN upscaling. The openi…</sub><br>
<a href="https://x.com/QgnVmh">@QgnVmh</a>
<br><a href="https://x.com/QgnVmh/status/2135692500975202770">原帖</a> · 2026-12-23
</td>
<td width="33%" valign="top">
<a id="x-chorus-music-video-for-jirai-funjatta-made-with-kling-4-5-preview-33203272"></a>
<a href="https://x.com/daxwalkerp/status/2134619836433203272"><img src="assets/previews/x-chorus-music-video-for-jirai-funjatta-made-with-kling-4-5-preview-33203272.gif" width="240" alt="用 Kling 4.5 Preview 制作的新曲《地雷、踏んじゃった？》副歌 MV"></a><br>
<b><a href="https://x.com/daxwalkerp/status/2134619836433203272">用 Kling 4.5 Preview 制作的新曲《地雷、踏んじゃった？》副歌 MV</a></b><br>
新曲副歌 MV。因 Muse 视频额度用完，作者让 Muse 构思提示词，再用 Kling 4.5 Preview 制作。回复里说后来把运镜、舞蹈和表情写得更细。提示词原文没有公开。<br>
<sub>Chorus music video for a new song. The Muse video quota had run out, so the author had Muse draft the prompt and made the video in Kling 4.5 Preview. A reply says later takes spec…</sub><br>
<a href="https://x.com/daxwalkerp">@daxwalkerp</a>
<br><a href="https://x.com/daxwalkerp/status/2134619836433203272">原帖</a> · 2026-12-20
</td>
</tr>
</table>

[全部 12 条](works/cases-music.zh-CN.md)

<a id="cases-creative"></a>

### 热门案例：文字、风格与创意

文字渲染、Logo 动画、画风保持等创意用法。 这里先列 9 条，共 22 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-little-santa-cat-26386985"></a>
<a href="https://x.com/keshiAIart/status/2136298089426386985"><img src="assets/previews/x-little-santa-cat-26386985.gif" width="240" alt="小圣诞猫"></a><br>
<b><a href="https://x.com/keshiAIart/status/2136298089426386985">小圣诞猫</a></b><br>
一只扮成圣诞老人的小猫短片，使用 Kling 4.5 Preview 制作。<br>
<sub>A short of a little cat dressed as Santa, made with Kling 4.5 Preview.</sub><br>
<a href="https://x.com/keshiAIart">@keshiAIart</a>
<br><a href="https://x.com/keshiAIart/status/2136298089426386985">原帖</a> · 2026-12-25
</td>
<td width="33%" valign="top">
<a id="x-magic-on-wheels-skateboard-piece-16082452"></a>
<a href="https://x.com/keshiAIart/status/2135933607416082452"><img src="assets/previews/x-magic-on-wheels-skateboard-piece-16082452.gif" width="240" alt="《轮上魔法》滑板短片"></a><br>
<b><a href="https://x.com/keshiAIart/status/2135933607416082452">《轮上魔法》滑板短片</a></b><br>
题为 Magic on Wheels 的创意短片：女孩踩着滑板穿过洒满阳光的小巷，一只猫走在前面，帖文标注 Kling 4.5 Preview。<br>
<sub>A creative clip titled Magic on Wheels: a girl rides a skateboard down a sunlit alley while a cat walks ahead, labeled Kling 4.5 Preview.</sub><br>
<a href="https://x.com/keshiAIart">@keshiAIart</a>
<br><a href="https://x.com/keshiAIart/status/2135933607416082452">原帖</a> · 2026-12-24
</td>
<td width="33%" valign="top">
<a id="x-folding-the-map-brought-the-castle-closer-90857033"></a>
<a href="https://x.com/sarischerika/status/2136604219490857033"><img src="assets/previews/x-folding-the-map-brought-the-castle-closer-90857033.gif" width="240" alt="把地图折起来，远处的城堡就近了"></a><br>
<b><a href="https://x.com/sarischerika/status/2136604219490857033">把地图折起来，远处的城堡就近了</a></b><br>
日文配文说把地图折起来之后地方就变近了。作者写明在 Cuddler 上用 Kling 4.5 Preview 制作。画面先是金黄草地像纸一样折起，再是湖对岸的城堡，以及门口回望的银发女孩。<br>
<sub>A fantasy clip whose Japanese caption says folding the map made places closer. The author says it was made with Kling 4.5 Preview on Cuddler. Frames show golden grass folding like…</sub><br>
<a href="https://x.com/sarischerika">@sarischerika</a>
<br><a href="https://x.com/sarischerika/status/2136604219490857033">原帖</a> · 2026-12-25
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-breakfast-by-an-underground-lake-57549858"></a>
<a href="https://x.com/sarischerika/status/2135879774157549858"><img src="assets/previews/x-breakfast-by-an-underground-lake-57549858.gif" width="240" alt="地底湖边的早餐"></a><br>
<b><a href="https://x.com/sarischerika/status/2135879774157549858">地底湖边的早餐</a></b><br>
题为地底湖早餐的短片，通过 Higgsfield 使用 Kling 4.5 Preview 制作。开场是洞穴湖边石岸上睡着的人，湖水呈青绿色。<br>
<sub>A clip titled breakfast by an underground lake, made with Higgsfield using Kling 4.5 Preview. The opening frame shows a sleeper on a stone shore beside a turquoise cave lake.</sub><br>
<a href="https://x.com/sarischerika">@sarischerika</a>
<br><a href="https://x.com/sarischerika/status/2135879774157549858">原帖</a> · 2026-12-23
</td>
<td width="33%" valign="top">
<a id="x-two-giant-cats-with-superpowers-64971240"></a>
<a href="https://x.com/visualsbyAyra/status/2132981841564971240"><img src="assets/previews/x-two-giant-cats-with-superpowers-64971240.gif" width="240" alt="两只巨型猫的超能力对决"></a><br>
<b><a href="https://x.com/visualsbyAyra/status/2132981841564971240">两只巨型猫的超能力对决</a></b><br>
两只拥有不同超能力的巨型猫咪对决短片，在 Renoise 上用可灵 4.5 Preview 制作。<br>
<sub>A short battle between two gigantic cats with different powers, made with Kling 4.5 Preview on Renoise.</sub><br>
<a href="https://x.com/visualsbyAyra">@visualsbyAyra</a>
<br><a href="https://x.com/visualsbyAyra/status/2132981841564971240">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-falling-asleep-in-a-planetarium-60822270"></a>
<a href="https://x.com/sarischerika/status/2136308478360822270"><img src="assets/previews/x-falling-asleep-in-a-planetarium-60822270.gif" width="240" alt="在天文馆里睡着了"></a><br>
<b><a href="https://x.com/sarischerika/status/2136308478360822270">在天文馆里睡着了</a></b><br>
关于在天文馆睡着的短片，通过 CapCut 使用 Kling 4.5 Preview 制作。<br>
<sub>A clip about falling asleep in a planetarium, made with CapCut using Kling 4.5 Preview.</sub><br>
<a href="https://x.com/sarischerika">@sarischerika</a>
<br><a href="https://x.com/sarischerika/status/2136308478360822270">原帖</a> · 2026-12-25
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-live-news-report-takes-a-wild-turn-08839422"></a>
<a href="https://x.com/AvaSmith771/status/2133228019208839422"><img src="assets/previews/x-live-news-report-takes-a-wild-turn-08839422.gif" width="240" alt="常规新闻直播突发离奇反转"></a><br>
<b><a href="https://x.com/AvaSmith771/status/2133228019208839422">常规新闻直播突发离奇反转</a></b><br>
在 Renoise 上使用可灵 4.5 Preview 制作的创意短片，一场普通的现场新闻播报突然走向失控反转。<br>
<sub>A routine live news broadcast escalates into an unexpected twist, created with Kling 4.5 Preview on Renoise.</sub><br>
<a href="https://x.com/AvaSmith771">@AvaSmith771</a>
<br><a href="https://x.com/AvaSmith771/status/2133228019208839422">原帖</a> · 2026-12-16
</td>
<td width="33%" valign="top">
<a id="x-realistic-paws-and-fur-in-motion-93212287"></a>
<a href="https://x.com/jessicaonweb/status/2132563790793212287"><img src="assets/previews/x-realistic-paws-and-fur-in-motion-93212287.gif" width="240" alt="爪子落地和毛发运动很真实"></a><br>
<b><a href="https://x.com/jessicaonweb/status/2132563790793212287">爪子落地和毛发运动很真实</a></b><br>
在 Higgsfield 上的测试：看爪子着地、毛发运动和整体动物动作。<br>
<sub>A test on Higgsfield: paw contact with the ground, fur movement and overall animal motion.</sub><br>
<a href="https://x.com/jessicaonweb">@jessicaonweb</a>
<br><a href="https://x.com/jessicaonweb/status/2132563790793212287">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-we-love-cats-09529057"></a>
<a href="https://x.com/keshiAIart/status/2133171658609529057"><img src="assets/previews/x-we-love-cats-09529057.gif" width="240" alt="我们爱猫"></a><br>
<b><a href="https://x.com/keshiAIart/status/2133171658609529057">我们爱猫</a></b><br>
keshiAIart 用可灵 4.5 Preview 做的猫咪短片，配文「我们爱猫！」。<br>
<sub>keshiAIart's cat clip made with Kling 4.5 Preview, captioned &quot;We love cats!&quot;</sub><br>
<a href="https://x.com/keshiAIart">@keshiAIart</a>
<br><a href="https://x.com/keshiAIart/status/2133171658609529057">原帖</a> · 2026-12-16
</td>
</tr>
</table>

[全部 22 条](works/cases-creative.zh-CN.md)

<a id="official"></a>

## 官方资源

可灵官方的帖子、页面和文档。 这里先列 6 条，共 9 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-launch-video-action-without-speed-ramps-81613928"></a>
<a href="https://x.com/Kling_ai/status/2132489260481613928"><img src="assets/previews/x-kling-4-5-preview-launch-video-action-without-speed-ramps-81613928.gif" width="240" alt="可灵 4.5 Preview 发布视频：不靠变速也有打击感"></a><br>
<b><a href="https://x.com/Kling_ai/status/2132489260481613928">可灵 4.5 Preview 发布视频：不靠变速也有打击感</a></b><br>
可灵官方发布帖：4.5 Preview 向订阅用户开放，API 只给部分企业和开发者，同时支持 MCP 和 CLI。配套短片主打闪避、击打和打斗编排。<br>
<sub>Kling's launch post: Kling 4.5 Preview opens to subscribers, with API access for select enterprise customers and developers plus MCP and CLI support. The reel focuses on dodges, h…</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132489260481613928">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-opens-to-all-creators-worldwide-73120079"></a>
<a href="https://x.com/Kling_ai/status/2133128956073120079"><img src="assets/previews/x-kling-4-5-preview-opens-to-all-creators-worldwide-73120079.gif" width="240" alt="可灵 4.5 Preview 向全球创作者开放"></a><br>
<b><a href="https://x.com/Kling_ai/status/2133128956073120079">可灵 4.5 Preview 向全球创作者开放</a></b><br>
官方宣布 4.5 Preview 在网页端和桌面端对全球创作者开放，也能通过 MCP、CLI 和插件接入，手机 App 稍后上线。<br>
<sub>Kling says the preview is now available to all creators on web and desktop, reachable through MCP, CLI and plugins, with the mobile app to follow.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2133128956073120079">原帖</a> · 2026-12-16
</td>
<td width="33%" valign="top">
<a id="x-from-native-30s-to-native-45s-a-desktop-filmmaking-test-13412102"></a>
<a href="https://x.com/Kling_ai/status/2132853199413412102"><img src="assets/previews/x-from-native-30s-to-native-45s-a-desktop-filmmaking-test-13412102.gif" width="240" alt="从原生 30 秒到 45 秒：一段桌面短片实验"></a><br>
<b><a href="https://x.com/Kling_ai/status/2132853199413412102">从原生 30 秒到 45 秒：一段桌面短片实验</a></b><br>
官方用一条连续 45 秒的长镜头演示：时长变长后，表情和反应有更多时间铺开。<br>
<sub>Kling's demo of one continuous 45-second take, showing how the longer length gives expressions and reactions room to play out.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132853199413412102">原帖</a> · 2026-12-15
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-draft-mode-iterate-in-480p-before-the-final-render-00557369"></a>
<a href="https://x.com/Kling_ai/status/2133040713600557369"><img src="assets/previews/x-draft-mode-iterate-in-480p-before-the-final-render-00557369.gif" width="240" alt="Draft Mode：先用 480p 试方向再出成片"></a><br>
<b><a href="https://x.com/Kling_ai/status/2133040713600557369">Draft Mode：先用 480p 试方向再出成片</a></b><br>
官方介绍 4.5 Preview 的草稿模式：先用低成本 480p 多试几个方向，满意的那条再出成片。<br>
<sub>Kling introduces Draft Mode in Kling 4.5 Preview: try several directions cheaply at 480p, then commit only the take you want.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2133040713600557369">原帖</a> · 2026-12-16
</td>
<td width="33%" valign="top">
<a id="web-kling-4-5-preview-feature-page"></a>
<a href="https://kling.ai/feature/kling-4-5-preview"><img src="https://s16-kling.kling.ai/kimg/EMXN1y8qSgoGdXBsb2FkEg55bGFiLXN0dW50LXNncBowY21zLW1hdGVyaWFsLzE3OTczMzM1OTgvNTdhdGtHb0lEQS9pbWFnZV9fM18ucG5n.origin?x-kcdn-pid=112372" width="240" alt="可灵 4.5 Preview 功能页"></a><br>
<b><a href="https://kling.ai/feature/kling-4-5-preview">可灵 4.5 Preview 功能页</a></b><br>
官方产品页：用文字或图片生成最长 45 秒带对白、音乐和音效的视频，并提供 480p 草稿。<br>
<sub>Official product page: text or image to up to 45 seconds of video with dialogue, music and sound effects, plus a 480p Draft.</sub><br>
<a href="https://kling.ai">@Kling AI</a>
<br><a href="https://kling.ai/feature/kling-4-5-preview">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="web-kling-4-5-preview-is-now-live-official-blog"></a>
<a href="https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access"><img src="https://static-44.klingai-cdn-aws.com/kling-blog/file/c9b0714088d7dcb8b5c2d0881f403940d8d250b4752b3e1d4b0c0446d6138850.png" width="240" alt="可灵 4.5 Preview 正式上线（官方博客）"></a><br>
<b><a href="https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access">可灵 4.5 Preview 正式上线（官方博客）</a></b><br>
官方发布文章：单次最长 45 秒，提示词最长 16000 tokens，动作和表演更强，有草稿模式；API 只对部分企业开放，并提供 Precision Mode。<br>
<sub>Launch post: up to 45 seconds per generation, prompts up to 16,000 tokens, stronger motion and performance, Draft Mode, and API access for select enterprise customers with a Preci…</sub><br>
<a href="https://kling.ai">@Kling AI</a>
<br><a href="https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access">原帖</a> · 2026-12-14
</td>
</tr>
</table>

[全部 9 条](works/official.zh-CN.md)

<a id="tutorials"></a>

## 教程与工作流

教程、工作流和上手指南。 这里先列 9 条，共 22 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-manga-page-to-anime-with-gpt-6-3-astra-and-kling-4-5-20409120"></a>
<a href="https://x.com/sulfursz/status/2132538983020409120"><img src="assets/previews/x-manga-page-to-anime-with-gpt-6-3-astra-and-kling-4-5-20409120.gif" width="240" alt="用 GPT-6.3 Astra 和可灵 4.5 把漫画页做成动画"></a><br>
<b><a href="https://x.com/sulfursz/status/2132538983020409120">用 GPT-6.3 Astra 和可灵 4.5 把漫画页做成动画</a></b><br>
五步工作流：先画原创漫画页，裁出首尾帧，写动作和声音，480p 打草稿，最后出 1080p。<br>
<sub>A five-step workflow: draw an original page, crop start and end frames, direct motion and sound, draft at 480p, then render 1080p.</sub><br>
<a href="https://x.com/sulfursz">@sulfursz</a>
<br><a href="https://x.com/sulfursz/status/2132538983020409120">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-step-by-step-ai-anime-fights-with-claude-and-kling-4-5-preview-93671840"></a>
<a href="https://x.com/dogukanbuilds/status/2133698606393671840"><img src="assets/previews/x-step-by-step-ai-anime-fights-with-claude-and-kling-4-5-preview-93671840.gif" width="240" alt="用 Claude 与 Kling 4.5 Preview 逐步制作 AI 动漫打斗"></a><br>
<b><a href="https://x.com/dogukanbuilds/status/2133698606393671840">用 Claude 与 Kling 4.5 Preview 逐步制作 AI 动漫打斗</a></b><br>
介绍在 Fal 上用 Claude 和 Kling 4.5 Preview 制作 AI 动漫打斗的分步流程，先把整场打斗画成九格漫画页。<br>
<sub>A step-by-step workflow for AI anime fights using Claude and Kling 4.5 Preview on Fal, starting by drawing the fight as a nine-panel manga page.</sub><br>
<a href="https://x.com/dogukanbuilds">@dogukanbuilds</a>
<br><a href="https://x.com/dogukanbuilds/status/2133698606393671840">原帖</a> · 2026-12-17
</td>
<td width="33%" valign="top">
<a id="x-reaching-kling-4-5-preview-through-kling-mcp-inside-codex-with-gpt-6-a-64367313"></a>
<a href="https://x.com/nrqa__/status/2135058762264367313"><img src="assets/previews/x-reaching-kling-4-5-preview-through-kling-mcp-inside-codex-with-gpt-6-a-64367313.gif" width="240" alt="在 Codex 里用 Kling MCP 调用可灵 4.5 Preview，分镜由 GPT-6 Astra 写出"></a><br>
<b><a href="https://x.com/nrqa__/status/2135058762264367313">在 Codex 里用 Kling MCP 调用可灵 4.5 Preview，分镜由 GPT-6 Astra 写出</a></b><br>
工作流说明：GPT-6 Astra 写出从雨夜到落雪的夜行列车分镜，再由 Kling MCP 交给可灵 4.5 Preview，一次生成 45 秒。作者称车窗框全程固定，第 26 秒车厢灯亮起。帖文写到 480p 在 12 月 21 日 24:00（UTC+8）前为每秒 0.014 美元，这条成片大约 0.63 美元。<br>
<sub>A workflow note: GPT-6 Astra wrote the shots for a night train ride from rain into snow, and Kling MCP sent them to Kling 4.5 Preview for one 45-second generation. The author says…</sub><br>
<a href="https://x.com/nrqa__">@nrqa__</a>
<br><a href="https://x.com/nrqa__/status/2135058762264367313">原帖</a> · 2026-12-21
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-animating-a-midjourney-ukiyo-e-oni-with-kling-4-5-preview-and-gpt-6-3-57554171"></a>
<a href="https://x.com/ibexdream/status/2135357185257554171"><img src="assets/previews/x-animating-a-midjourney-ukiyo-e-oni-with-kling-4-5-preview-and-gpt-6-3-57554171.gif" width="240" alt="用 Kling 4.5 Preview 和 GPT-6.3 Astra 让 Midjourney 浮世绘鬼怪动起来"></a><br>
<b><a href="https://x.com/ibexdream/status/2135357185257554171">用 Kling 4.5 Preview 和 GPT-6.3 Astra 让 Midjourney 浮世绘鬼怪动起来</a></b><br>
作者用 Kling 4.5 Preview 给 Midjourney v9 图像做动画，并用 GPT-6.3 Astra 指导动作。画面是浮世绘风格的持棒鬼怪，随后切到背上的火焰特写。帖文说回复里会放几组 sref 组合。<br>
<sub>The author animates a Midjourney v9 image with Kling 4.5 Preview and uses GPT-6.3 Astra for motion direction. Frames show a ukiyo-e style horned oni with a spiked club, then a clo…</sub><br>
<a href="https://x.com/ibexdream">@ibexdream</a>
<br><a href="https://x.com/ibexdream/status/2135357185257554171">原帖</a> · 2026-12-22
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588"></a>
<a href="https://x.com/techhalla/status/2132623978258923588"><img src="assets/previews/x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588.gif" width="240" alt="在 Magnific 用可灵 4.5 Preview，附完整提示词"></a><br>
<b><a href="https://x.com/techhalla/status/2132623978258923588">在 Magnific 用可灵 4.5 Preview，附完整提示词</a></b><br>
techhalla 的串：在 Magnific 里使用，一条提示词，先 480p 草稿再 1080p，并附上 80 年代复古风的分时段提示词。<br>
<sub>techhalla's thread on using the model in Magnific: one prompt, 480p draft then 1080p, plus his timed prompt for a retro-1980s sequence.</sub><br>
<a href="https://x.com/techhalla">@techhalla</a>
<br><a href="https://x.com/techhalla/status/2132623978258923588">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-comfyui-workflow-lora-frames-astra-prompt-draft-then-upscale-40524821"></a>
<a href="https://x.com/hellorob/status/2132975032540524821"><img src="assets/previews/x-comfyui-workflow-lora-frames-astra-prompt-draft-then-upscale-40524821.gif" width="240" alt="ComfyUI 工作流：LoRA 首尾帧 + Astra 写提示词 + 样片再放大"></a><br>
<b><a href="https://x.com/hellorob/status/2132975032540524821">ComfyUI 工作流：LoRA 首尾帧 + Astra 写提示词 + 样片再放大</a></b><br>
ComfyUI 流程：用 MiniMax H3 图像 LoRA 生成首尾帧，GPT-6.3 Astra 写提示词，再用可灵 4.5 Preview 跑 480p 样片并放大到 1080p。<br>
<sub>A ComfyUI pipeline: MiniMax H3 image LoRA for the first and last frames, GPT-6.3 Astra for the prompt, then a Kling 4.5 Preview 480p draft upscaled to 1080p.</sub><br>
<a href="https://x.com/hellorob">@hellorob</a>
<br><a href="https://x.com/hellorob/status/2132975032540524821">原帖</a> · 2026-12-15
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-kling-4-5-animation-director-master-skill-from-four-anime-showdowns-50795237"></a>
<a href="https://x.com/joshesye/status/2134604471950795237"><img src="https://pbs.twimg.com/media/HZ-hYzjWIAAiq0o.jpg" width="240" alt="四场动漫对决整理出的「可灵 4.5 动画导演大师」Skill"></a><br>
<b><a href="https://x.com/joshesye/status/2134604471950795237">四场动漫对决整理出的「可灵 4.5 动画导演大师」Skill</a></b><br>
作者用可灵 4.5 做了四场动漫对决，并把聊剧情、写 MJ 首帧、拆 32 镜动作描述和样片返工改提示词的流程整理成导演 Skill。制作过程写在引用的文章里。<br>
<sub>The author made four anime battles with Kling 4.5 and packed the workflow—story, Midjourney first frames, 32-shot action descriptions, and prompt revisions—into a director skill.…</sub><br>
<a href="https://x.com/joshesye">@joshesye</a>
<br><a href="https://x.com/joshesye/status/2134604471950795237">原帖</a> · 2026-12-20
</td>
<td width="33%" valign="top">
<a id="x-anime-short-directed-by-voice-notes-claude-higgsfield-mcp-kling-4-5-66377623"></a>
<a href="https://x.com/PJaccetturo/status/2133359786666377623"><img src="https://pbs.twimg.com/amplify_video_thumb/2133355706527215616/img/LcoVfOk8jAHN3gQY.jpg" width="240" alt="用语音批注导演的动画短片：Claude + Higgsfield MCP + Kling 4.5"></a><br>
<b><a href="https://x.com/PJaccetturo/status/2133359786666377623">用语音批注导演的动画短片：Claude + Higgsfield MCP + Kling 4.5</a></b><br>
拆解导演 Shakhnazar Borboev 的一部动画短片：Claude 通过 Higgsfield MCP 跑完制作，首帧用带编号的角色/场景参考表，多个场景塞进一条 45 秒镜头；帖子公开了全部提示词和一份 DIRECTOR.md。<br>
<sub>Thread breaking down an anime short by director Shakhnazar Borboev: Claude drove Higgsfield over MCP, a numbered reference sheet served as the first frame, scenes were packed into…</sub><br>
<a href="https://x.com/PJaccetturo">@PJaccetturo</a>
<br><a href="https://x.com/PJaccetturo/status/2133359786666377623">原帖</a> · 2026-12-17
</td>
<td width="33%" valign="top">
<a id="x-ten-transition-and-effect-ideas-for-kling-4-5-preview-51604025"></a>
<a href="https://x.com/zhouluobo/status/2134979696651604025"><img src="https://pbs.twimg.com/media/HaDN4yHXMAAJRxe.jpg" width="240" alt="可灵 4.5 Preview 的十种转场和特效做法"></a><br>
<b><a href="https://x.com/zhouluobo/status/2134979696651604025">可灵 4.5 Preview 的十种转场和特效做法</a></b><br>
十张可灵 4.5 Preview 转场和特效卡片，从一镜到底穿梭、微距穿越，到水面倒影翻转。每张卡片都写了步骤、导演参数和英文提示词公式。<br>
<sub>Ten Kling 4.5 Preview transition and effect cards, from a one-take flythrough and a macro pass-through to a water-reflection flip. Each card prints a workflow, directing notes, an…</sub><br>
<a href="https://x.com/zhouluobo">@zhouluobo</a>
<br><a href="https://x.com/zhouluobo/status/2134979696651604025">原帖</a> · 2026-12-21
<br><a href="works/prompts.zh-CN.md#x-ten-transition-and-effect-ideas-for-kling-4-5-preview-51604025">提示词全文</a>
</td>
</tr>
</table>

[全部 22 条](works/tutorials.zh-CN.md)

<a id="prompts"></a>

## 提示词

作者公开了提示词原文的作品。点开「提示词」可看全文。 这里先列 9 条，共 32 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027"></a>
<a href="https://x.com/pt5films/status/2132859394400383027"><img src="assets/previews/x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027.gif" width="240" alt="芬国昐对决魔苟斯：一次生成 39 个镜头"></a><br>
<b><a href="https://x.com/pt5films/status/2132859394400383027">芬国昐对决魔苟斯：一次生成 39 个镜头</a></b><br>
用水墨动漫风格演绎托尔金笔下的决斗：一次生成 45 秒、39 个镜头。作者在串里讲了首尾帧的思路并给出完整提示词。<br>
<sub>An ink-style anime take on Tolkien's duel: 45 seconds and 39 cuts from one generation, with a thread on start/end frames and the full prompt.</sub><br>
<a href="https://x.com/pt5films">@pt5films</a>
<br><a href="https://x.com/pt5films/status/2132859394400383027">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-astronaut-before-a-vast-alien-organism-54768841"></a>
<a href="https://x.com/Alin_Reaper05/status/2131407100454768841"><img src="assets/previews/x-astronaut-before-a-vast-alien-organism-54768841.gif" width="240" alt="宇航员面对巨大的外星生物"></a><br>
<b><a href="https://x.com/Alin_Reaper05/status/2131407100454768841">宇航员面对巨大的外星生物</a></b><br>
科幻场景：地下洞穴里，一名宇航员独自面对巨大的外星生物。作者在回复里贴出了提示词。<br>
<sub>A sci-fi scene of a lone astronaut in a subterranean chamber; the author posts the prompt in the replies.</sub><br>
<a href="https://x.com/Alin_Reaper05">@Alin_Reaper05</a>
<br><a href="https://x.com/Alin_Reaper05/status/2131407100454768841">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-astronaut-before-a-vast-alien-organism-54768841">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-twilight-exorcist-kunoichi-45-seconds-of-anime-action-81310390"></a>
<a href="https://x.com/towya_aillust/status/2131720079981310390"><img src="assets/previews/x-twilight-exorcist-kunoichi-45-seconds-of-anime-action-81310390.gif" width="240" alt="宵闇祓忍：45 秒动漫动作戏"></a><br>
<b><a href="https://x.com/towya_aillust/status/2131720079981310390">宵闇祓忍：45 秒动漫动作戏</a></b><br>
把一场 2.5D 动漫打斗塞进 45 秒，作者在回复里给出按时间分段的完整提示词。<br>
<sub>A 2.5D anime fight packed into 45 seconds. The author shares the full timed prompt in the replies.</sub><br>
<a href="https://x.com/towya_aillust">@towya_aillust</a>
<br><a href="https://x.com/towya_aillust/status/2131720079981310390">原帖</a> · 2026-12-12
<br><a href="works/prompts.zh-CN.md#x-twilight-exorcist-kunoichi-45-seconds-of-anime-action-81310390">提示词全文</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-furnace-golem-versus-porcelain-automaton-92978145"></a>
<a href="https://x.com/Noor_ul_ain43/status/2136654527092978145"><img src="assets/previews/x-furnace-golem-versus-porcelain-automaton-92978145.gif" width="240" alt="熔炉魔像对瓷偶，附完整提示词"></a><br>
<b><a href="https://x.com/Noor_ul_ain43/status/2136654527092978145">熔炉魔像对瓷偶，附完整提示词</a></b><br>
熔炉魔像与瓷偶在沙漠里对打，帖文标明 Kling 4.5。画面里双方在水雾中对峙，随后有人飞过地球，再出现一张发红光的脸部特写。提示词写在原帖，作者又在自己的回复里补完。<br>
<sub>A desert fight between a furnace golem and a porcelain figure, posted as a Kling 4.5 clip. Frames show the two facing each other in spray, a figure flying above the planet, and a…</sub><br>
<a href="https://x.com/Noor_ul_ain43">@Noor_ul_ain43</a>
<br><a href="https://x.com/Noor_ul_ain43/status/2136654527092978145">原帖</a> · 2026-12-26
<br><a href="works/prompts.zh-CN.md#x-furnace-golem-versus-porcelain-automaton-92978145">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182"></a>
<a href="https://x.com/umesh_ai/status/2131292990962549182"><img src="assets/previews/x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182.gif" width="240" alt="孩子、修枝剪和巨大的树影"></a><br>
<b><a href="https://x.com/umesh_ai/status/2131292990962549182">孩子、修枝剪和巨大的树影</a></b><br>
15 秒的诗意实验：孩子刚要剪小树苗的枝，巨大树影里对应的枝先掉了下来。提示词就在帖子里。<br>
<sub>A 15-second poetic experiment: cutting a sapling's branch makes its huge shadow lose a branch first. The prompt is in the post.</sub><br>
<a href="https://x.com/umesh_ai">@umesh_ai</a>
<br><a href="https://x.com/umesh_ai/status/2131292990962549182">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-vertical-action-cam-one-take-48523365"></a>
<a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365"><img src="assets/previews/x-vertical-action-cam-one-take-48523365.gif" width="240" alt="竖屏运动相机视角一镜到底"></a><br>
<b><a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365">竖屏运动相机视角一镜到底</a></b><br>
竖屏 9:16、按真实速度拍的 45 秒连续镜头，作者在回复里贴出完整提示词。<br>
<sub>A 45-second 9:16 continuous take at real-time speed. The author posts the full prompt in the replies.</sub><br>
<a href="https://x.com/seiiiiiiiiiiru">@seiiiiiiiiiiru</a>
<br><a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-vertical-action-cam-one-take-48523365">提示词全文</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588"></a>
<a href="https://x.com/techhalla/status/2132623978258923588"><img src="assets/previews/x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588.gif" width="240" alt="在 Magnific 用可灵 4.5 Preview，附完整提示词"></a><br>
<b><a href="https://x.com/techhalla/status/2132623978258923588">在 Magnific 用可灵 4.5 Preview，附完整提示词</a></b><br>
techhalla 的串：在 Magnific 里使用，一条提示词，先 480p 草稿再 1080p，并附上 80 年代复古风的分时段提示词。<br>
<sub>techhalla's thread on using the model in Magnific: one prompt, 480p draft then 1080p, plus his timed prompt for a retro-1980s sequence.</sub><br>
<a href="https://x.com/techhalla">@techhalla</a>
<br><a href="https://x.com/techhalla/status/2132623978258923588">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-the-last-summoning-cosmic-horror-ritual-34829537"></a>
<a href="https://x.com/techhalla/status/2132687098834829537"><img src="assets/previews/x-the-last-summoning-cosmic-horror-ritual-34829537.gif" width="240" alt="最后的召唤：宇宙恐怖仪式"></a><br>
<b><a href="https://x.com/techhalla/status/2132687098834829537">最后的召唤：宇宙恐怖仪式</a></b><br>
死灵法师的仪式唤醒了远比他强大的存在。完整提示词就在帖子里。<br>
<sub>A necromancer's ritual wakes something far bigger than him. The full prompt is in the post.</sub><br>
<a href="https://x.com/techhalla">@techhalla</a>
<br><a href="https://x.com/techhalla/status/2132687098834829537">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-the-last-summoning-cosmic-horror-ritual-34829537">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-korean-style-action-film-in-one-text-to-video-pass-86328885"></a>
<a href="https://x.com/agi_aibusi/status/2131699087586328885"><img src="assets/previews/x-korean-style-action-film-in-one-text-to-video-pass-86328885.gif" width="240" alt="一次文生视频出的韩式动作片"></a><br>
<b><a href="https://x.com/agi_aibusi/status/2131699087586328885">一次文生视频出的韩式动作片</a></b><br>
纯文字一次生成 45 秒。作者说慢动作打斗和被水打湿的效果比以前好，并在串里贴出完整提示词。<br>
<sub>45 seconds of text-to-video in one shot. The author notes better slow-motion action and wet surfaces, and posts the full prompt in the thread.</sub><br>
<a href="https://x.com/agi_aibusi">@agi_aibusi</a>
<br><a href="https://x.com/agi_aibusi/status/2131699087586328885">原帖</a> · 2026-12-12
<br><a href="works/prompts.zh-CN.md#x-korean-style-action-film-in-one-text-to-video-pass-86328885">提示词全文</a>
</td>
</tr>
</table>

[全部 32 条](works/prompts.zh-CN.md)

<a id="limits"></a>

## 局限与观察

目前能看到的局限、瑕疵和使用限制。 这里先列 7 条，共 7 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-2-5d-and-3d-styles-now-move-too-much-22298022"></a>
<a href="https://x.com/nbykos/status/2131298472322298022"><img src="assets/previews/x-2-5d-and-3d-styles-now-move-too-much-22298022.gif" width="240" alt="2.5D 和 3D 风格动得过头"></a><br>
<b><a href="https://x.com/nbykos/status/2131298472322298022">2.5D 和 3D 风格动得过头</a></b><br>
nbykos 发现简单线条角色更好控制，以前好用的 2.5D 和 3D 风格现在动得过头，可能和还是 Preview 有关。<br>
<sub>nbykos finds simple line characters easier, while 2.5D and 3D styles that used to be easy now move excessively, possibly because it's a preview.</sub><br>
<a href="https://x.com/nbykos">@nbykos</a>
<br><a href="https://x.com/nbykos/status/2131298472322298022">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-motion-glitches-that-look-like-broken-3d-77294407"></a>
<a href="https://x.com/nbykos/status/2131296003777294407"><img src="assets/previews/x-motion-glitches-that-look-like-broken-3d-77294407.gif" width="240" alt="像 3D 出错一样的动作瑕疵"></a><br>
<b><a href="https://x.com/nbykos/status/2131296003777294407">像 3D 出错一样的动作瑕疵</a></b><br>
作者指出某些瞬间（比如结尾手的抖动）很像 3D 管线出错时的样子。<br>
<sub>The author points to moments, like a trembling hand at the end, where the motion looks like a 3D pipeline glitch.</sub><br>
<a href="https://x.com/nbykos">@nbykos</a>
<br><a href="https://x.com/nbykos/status/2131296003777294407">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-unsatisfactory-kling-4-5-higgsfield-test-17421894"></a>
<a href="https://x.com/satyaXBT/status/2133187825017421894"><img src="assets/previews/x-unsatisfactory-kling-4-5-higgsfield-test-17421894.gif" width="240" alt="实测反馈：在 Higgsfield 上试拍可灵 4.5 Preview 仍未达预期"></a><br>
<b><a href="https://x.com/satyaXBT/status/2133187825017421894">实测反馈：在 Higgsfield 上试拍可灵 4.5 Preview 仍未达预期</a></b><br>
印尼创作者分享实测片段，坦言在 Higgsfield 上用可灵 4.5 Preview 生成 AI 视频依然很难达到满意效果。<br>
<sub>Indonesian creator shares a candid test clip noting they still struggled to get a satisfactory video result from Kling 4.5 Preview on Higgsfield.</sub><br>
<a href="https://x.com/satyaXBT">@satyaXBT</a>
<br><a href="https://x.com/satyaXBT/status/2133187825017421894">原帖</a> · 2026-12-16
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-a-12-second-1080p-kling-4-5-preview-clip-that-cost-180-inspiration-cre-67655660"></a>
<a href="https://x.com/niulaibaola/status/2135311647367655660"><img src="assets/previews/x-a-12-second-1080p-kling-4-5-preview-clip-that-cost-180-inspiration-cre-67655660.gif" width="240" alt="一条 1080p、12 秒的可灵 4.5 Preview，花费 180 灵感值"></a><br>
<b><a href="https://x.com/niulaibaola/status/2135311647367655660">一条 1080p、12 秒的可灵 4.5 Preview，花费 180 灵感值</a></b><br>
作者记录这条可灵 4.5 Preview 为 1080p、12 秒，花费 180 灵感值，并说尾帧没选好，效果有点垮。画面是蓝发女仆端着米饭和木勺，随后切到微笑特写。<br>
<sub>The author reports a 1080p, 12-second Kling 4.5 Preview clip cost 180 inspiration credits, and says a poorly chosen end frame made the result sag. Frames show a blue-haired maid h…</sub><br>
<a href="https://x.com/niulaibaola">@niulaibaola</a>
<br><a href="https://x.com/niulaibaola/status/2135311647367655660">原帖</a> · 2026-12-22
</td>
<td width="33%" valign="top">
<a id="x-45-seconds-and-draft-but-no-omni-yet-75759151"></a>
<a href="https://x.com/h64g_/status/2131305945875759151"><img src="assets/previews/x-45-seconds-and-draft-but-no-omni-yet-75759151.gif" width="240" alt="有 45 秒和草稿模式，但暂时没有 Omni"></a><br>
<b><a href="https://x.com/h64g_/status/2131305945875759151">有 45 秒和草稿模式，但暂时没有 Omni</a></b><br>
h64g_ 记录了先 480p 预览再出 1080p 的流程，同时指出暂时用不了 Omni 参考，只能用首尾帧。<br>
<sub>h64g_ notes the 480p preview then 1080p flow, and that Omni references weren't available yet; only first and last frames could be used.</sub><br>
<a href="https://x.com/h64g_">@h64g_</a>
<br><a href="https://x.com/h64g_/status/2131305945875759151">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-capcut-plugin-could-not-run-kling-4-5-preview-29938183"></a>
<a href="https://x.com/pan_dot_hironi3/status/2136883510329938183"><img src="assets/previews/x-capcut-plugin-could-not-run-kling-4-5-preview-29938183.gif" width="240" alt="CapCut 插件跑不了 Kling 4.5 Preview"></a><br>
<b><a href="https://x.com/pan_dot_hironi3/status/2136883510329938183">CapCut 插件跑不了 Kling 4.5 Preview</a></b><br>
作者在 ChatGPT 里测试 CapCut 插件时，插件无法使用 Kling 4.5 Preview，只好改到视频工作室生成。帖文说从聊天可以生成，而以前从画布也可以。附带短片是积水的图书馆，垂着绿植，水里有鱼。<br>
<sub>While testing the CapCut plugin in ChatGPT, the author could not use Kling 4.5 Preview there and generated in the video studio instead. The post says chat could generate it, while…</sub><br>
<a href="https://x.com/pan_dot_hironi3">@pan_dot_hironi3</a>
<br><a href="https://x.com/pan_dot_hironi3/status/2136883510329938183">原帖</a> · 2026-12-26
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-first-kling-4-5-one-shot-heavenly-gate-then-floatier-characters-00613781"></a>
<a href="https://x.com/masterandli/status/2134440177900613781"><img src="assets/previews/x-first-kling-4-5-one-shot-heavenly-gate-then-floatier-characters-00613781.gif" width="240" alt="第一次用可灵 4.5：天门段落之后人物有点飘"></a><br>
<b><a href="https://x.com/masterandli/status/2134440177900613781">第一次用可灵 4.5：天门段落之后人物有点飘</a></b><br>
第一次用可灵 4.5 一次性生成。作者说前面天门段落很突出，后面效果一般、人物有点飘，共消耗 Libtv 404 积分。<br>
<sub>A first one-shot generation with Kling 4.5. The author says the opening heavenly-gate section was striking, later parts were weaker and characters looked floaty, and the run cost…</sub><br>
<a href="https://x.com/masterandli">@masterandli</a>
<br><a href="https://x.com/masterandli/status/2134440177900613781">原帖</a> · 2026-12-20
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

[全部 7 条](works/limits.zh-CN.md)

<a id="reviews-comparisons"></a>

## 评测、榜单与对比

评测、竞技场榜单，以及和其他视频模型的对比。 这里先列 9 条，共 51 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-1-in-animation-on-higgsfield-arena-34198809"></a>
<a href="https://x.com/higgsfield_ai/status/2132523225234198809"><img src="assets/previews/x-1-in-animation-on-higgsfield-arena-34198809.gif" width="240" alt="Higgsfield 竞技场动画榜第一"></a><br>
<b><a href="https://x.com/higgsfield_ai/status/2132523225234198809">Higgsfield 竞技场动画榜第一</a></b><br>
Higgsfield 公布：4.5 Preview 首次上榜即为动画类第一，得分 1174，胜率 72.7%，比 HappyWan 高 81 分，依据是盲测投票。<br>
<sub>Higgsfield reports Kling 4.5 Preview debuting at #1 in Animation: score 1174, 72.7% win rate, 81 points over HappyWan, from blind votes.</sub><br>
<a href="https://x.com/higgsfield_ai">@higgsfield_ai</a>
<br><a href="https://x.com/higgsfield_ai/status/2132523225234198809">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-reproducing-a-shared-workflow-plus-a-four-model-bake-off-24210240"></a>
<a href="https://x.com/lifeofc/status/2132939205324210240"><img src="assets/previews/x-reproducing-a-shared-workflow-plus-a-four-model-bake-off-24210240.gif" width="240" alt="复现公开工作流，再做四模型同题对比"></a><br>
<b><a href="https://x.com/lifeofc/status/2132939205324210240">复现公开工作流，再做四模型同题对比</a></b><br>
作者用新角色复现了 @mdmadeit 的工作流，再用同一提示词对比可灵 4.5、可灵 4、Seedance 2.5 和 HappyWan。结论：4.5 的优势是 45 秒、每秒更便宜和样片模式，暂时没有 4K 和参考图生视频。<br>
<sub>Reproduces @mdmadeit's workflow with a new character, then runs the same prompt on Kling 4.5, Kling 4, Seedance 2.5 and HappyWan. Takeaways: 45 seconds, lower price per second and…</sub><br>
<a href="https://x.com/lifeofc">@lifeofc</a>
<br><a href="https://x.com/lifeofc/status/2132939205324210240">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-vs-seedance-2-6-face-detail-comparison-on-dreamina-80368798"></a>
<a href="https://x.com/Tech_Apex0/status/2135206185280368798"><img src="assets/previews/x-kling-4-5-vs-seedance-2-6-face-detail-comparison-on-dreamina-80368798.gif" width="240" alt="在 Dreamina 上对比 Kling 4.5 与 Seedance 2.6 的面部细节"></a><br>
<b><a href="https://x.com/Tech_Apex0/status/2135206185280368798">在 Dreamina 上对比 Kling 4.5 与 Seedance 2.6 的面部细节</a></b><br>
作者在 Dreamina 上把两段视频停在动作中途对比。作者称动作加快后 Kling 4.5 的面部细节丢失，Seedance 2.6 的面部和服装仍较清楚。画面上方是金色机械拳，下方是 Kling 4.5 的出拳，随后是两名角色对打的分屏。<br>
<sub>A paused side-by-side test on Dreamina. The author says Kling 4.5 faces lost detail once the action sped up, while Seedance 2.6 kept faces and outfits clearer. Frames show a gold…</sub><br>
<a href="https://x.com/Tech_Apex0">@Tech_Apex0</a>
<br><a href="https://x.com/Tech_Apex0/status/2135206185280368798">原帖</a> · 2026-12-22
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-vs-happywan-78742485"></a>
<a href="https://x.com/imvn_noir/status/2131397105478742485"><img src="assets/previews/x-kling-4-5-preview-vs-happywan-78742485.gif" width="240" alt="可灵 4.5 Preview 对比 HappyWan"></a><br>
<b><a href="https://x.com/imvn_noir/status/2131397105478742485">可灵 4.5 Preview 对比 HappyWan</a></b><br>
两个模型同场对比的片段。<br>
<sub>A side-by-side clip of the two models.</sub><br>
<a href="https://x.com/imvn_noir">@imvn_noir</a>
<br><a href="https://x.com/imvn_noir/status/2131397105478742485">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-vs-happywan-45-seconds-each-71043613"></a>
<a href="https://x.com/JSFILMZ0412/status/2132591384771043613"><img src="assets/previews/x-kling-4-5-vs-happywan-45-seconds-each-71043613.gif" width="240" alt="可灵 4.5 对比 HappyWan：各 45 秒"></a><br>
<b><a href="https://x.com/JSFILMZ0412/status/2132591384771043613">可灵 4.5 对比 HappyWan：各 45 秒</a></b><br>
JSFILMZ0412 在 Higgsfield 上对比两者：2.5D 动漫打斗、纯文生视频和写实表演，还对比了 1080p 价格。<br>
<sub>JSFILMZ0412 compares them on Higgsfield across 2.5D anime fights, text-to-video and realistic acting, including 1080p pricing.</sub><br>
<a href="https://x.com/JSFILMZ0412">@JSFILMZ0412</a>
<br><a href="https://x.com/JSFILMZ0412/status/2132591384771043613">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-same-prompt-comparison-kling-4-5-vs-seedance-36210427"></a>
<a href="https://x.com/p_l_a_n_l_o_s/status/2133566417136210427"><img src="assets/previews/x-same-prompt-comparison-kling-4-5-vs-seedance-36210427.gif" width="240" alt="同提示词横测：可灵 4.5 对比 Seedance"></a><br>
<b><a href="https://x.com/p_l_a_n_l_o_s/status/2133566417136210427">同提示词横测：可灵 4.5 对比 Seedance</a></b><br>
同一提示词下对比 Seedance 与可灵 4.5：作者更喜欢 Seedance 的画面表现，但认为可灵 4.5 最长 45 秒的时长让叙事更有呼吸感。<br>
<sub>Side-by-side prompt test against Seedance: the author prefers Seedance's result overall, but notes Kling 4.5's 45-second length gives the scene room to breathe.</sub><br>
<a href="https://x.com/p_l_a_n_l_o_s">@p_l_a_n_l_o_s</a>
<br><a href="https://x.com/p_l_a_n_l_o_s/status/2133566417136210427">原帖</a> · 2026-12-17
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-what-3-buys-kling-4-5-vs-seedance-2-5-shots-38599006"></a>
<a href="https://x.com/ClubAiworld/status/2133201464738599006"><img src="https://pbs.twimg.com/media/HZqna99aEAA_KB5.jpg" width="240" alt="3 美元能做几个镜头：可灵 4.5 对比 Seedance 2.5"></a><br>
<b><a href="https://x.com/ClubAiworld/status/2133201464738599006">3 美元能做几个镜头：可灵 4.5 对比 Seedance 2.5</a></b><br>
动作戏的成本对比：按 1080p 促销起步价，3 美元在可灵 4.5 能做 8 个镜头，在即梦 Dreamina 的 Seedance 2.5 只能做 1 个。<br>
<sub>Price comparison for action scenes: at promotional 1080p starting rates, $3 gets 8 shots with Kling 4.5 versus 1 with Seedance 2.5 on Dreamina.</sub><br>
<a href="https://x.com/ClubAiworld">@ClubAiworld</a>
<br><a href="https://x.com/ClubAiworld/status/2133201464738599006">原帖</a> · 2026-12-16
</td>
<td width="33%" valign="top">
<a id="x-5-in-a-text-to-video-arena-78866253"></a>
<a href="https://x.com/Intelligence_ai/status/2132936231478866253"><img src="https://pbs.twimg.com/media/HZj7c-dWQAAhbbX.jpg" width="240" alt="文生视频竞技场第五"></a><br>
<b><a href="https://x.com/Intelligence_ai/status/2132936231478866253">文生视频竞技场第五</a></b><br>
Intelligence_ai 的文生视频竞技场里，4.5 Preview 排第五，比 4.0 高 10 名；该帐号称它便宜 1.2 倍、快 2 倍。<br>
<sub>Intelligence_ai places Kling 4.5 Preview at #5 in its text-to-video arena, 10 places above Kling 4.0, and says it is 1.2× cheaper and 2× faster.</sub><br>
<a href="https://x.com/Intelligence_ai">@Intelligence_ai</a>
<br><a href="https://x.com/Intelligence_ai/status/2132936231478866253">原帖</a> · 2026-12-16
</td>
<td width="33%" valign="top">
<a id="x-anime-fight-cost-seedance-2-0-vs-kling-4-5-67217845"></a>
<a href="https://x.com/GTOmindset/status/2132743272867217845"><img src="assets/previews/x-anime-fight-cost-seedance-2-0-vs-kling-4-5-67217845.gif" width="240" alt="动漫打斗成本：Seedance 2.0 对比可灵 4.5"></a><br>
<b><a href="https://x.com/GTOmindset/status/2132743272867217845">动漫打斗成本：Seedance 2.0 对比可灵 4.5</a></b><br>
作者称同一段打斗戏 Seedance 2.0 花了 28.69 美元，可灵 4.5 花了 8.27 美元，并认为可灵效果更好。<br>
<sub>The author reports $28.69 on Seedance 2.0 vs $8.27 on Kling 4.5 for the same fight scene, and prefers Kling's result.</sub><br>
<a href="https://x.com/GTOmindset">@GTOmindset</a>
<br><a href="https://x.com/GTOmindset/status/2132743272867217845">原帖</a> · 2026-12-15
</td>
</tr>
</table>

[全部 51 条](works/reviews-comparisons.zh-CN.md)

<a id="tools-platforms"></a>

## API、平台与工具

能调用可灵 4.5 的 API、平台、插件和工具。 这里先列 6 条，共 10 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-youart-7-day-unlimited-kling-4-5-preview-84168606"></a>
<a href="https://x.com/YouArtStudio/status/2133595726584168606"><img src="assets/previews/x-youart-7-day-unlimited-kling-4-5-preview-84168606.gif" width="240" alt="YouArt 上线可灵 4.5 Preview（Max 会员 7 天不限量）"></a><br>
<b><a href="https://x.com/YouArtStudio/status/2133595726584168606">YouArt 上线可灵 4.5 Preview（Max 会员 7 天不限量）</a></b><br>
YouArt 平台宣布 Max 计划上线 7 天不限量可灵 4.5 Preview，并附带雨夜斑马线、黑白漫画列车战到月球陨石坑的连续匹配剪辑样片。<br>
<sub>YouArt Studio announces 7-day unlimited Kling 4.5 Preview access on its Max plan, accompanied by a multi-scene match-cut showcase.</sub><br>
<a href="https://x.com/YouArtStudio">@YouArtStudio</a>
<br><a href="https://x.com/YouArtStudio/status/2133595726584168606">原帖</a> · 2026-12-17
</td>
<td width="33%" valign="top">
<a id="x-topview-gpt-6-3-astra-kling-4-5-street-fight-35570444"></a>
<a href="https://x.com/TopviewAIhq/status/2133191916535570444"><img src="assets/previews/x-topview-gpt-6-3-astra-kling-4-5-street-fight-35570444.gif" width="240" alt="Topview 上线可灵 4.5 Preview 与 GPT-6.3 Astra 联动"></a><br>
<b><a href="https://x.com/TopviewAIhq/status/2133191916535570444">Topview 上线可灵 4.5 Preview 与 GPT-6.3 Astra 联动</a></b><br>
Topview 宣布同时上线 GPT-6.3 Astra 与可灵 4.5 Preview，并展示由前者分镜绘制、后者动态化的漫画风街头格斗案例。<br>
<sub>Topview announces both GPT-6.3 Astra and Kling 4.5 Preview live on its platform, demonstrated with a manga-style street fight clip.</sub><br>
<a href="https://x.com/TopviewAIhq">@TopviewAIhq</a>
<br><a href="https://x.com/TopviewAIhq/status/2133191916535570444">原帖</a> · 2026-12-16
</td>
<td width="33%" valign="top">
<a id="x-krea-adds-kling-4-5-preview-glass-demo-69138186"></a>
<a href="https://x.com/pcneko_lab/status/2133491138569138186"><img src="assets/previews/x-krea-adds-kling-4-5-preview-glass-demo-69138186.gif" width="240" alt="Krea 上线可灵 4.5 Preview（玻璃质感测试短片）"></a><br>
<b><a href="https://x.com/pcneko_lab/status/2133491138569138186">Krea 上线可灵 4.5 Preview（玻璃质感测试短片）</a></b><br>
创作者实测可灵 4.5 Preview 已正式登陆 Krea，并放出一段以玻璃质感与动态为主题的测试视频。<br>
<sub>Hands-on demo noting that Kling 4.5 Preview is now available on Krea, testing glass visuals and motion.</sub><br>
<a href="https://x.com/pcneko_lab">@pcneko_lab</a>
<br><a href="https://x.com/pcneko_lab/status/2133491138569138186">原帖</a> · 2026-12-17
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="web-kling-4-5-preview-in-comfyui-partner-nodes"></a>
<a href="https://comfy.org/zh-CN/kling-4-5"><img src="https://media.comfy.org/website/kling-4-5/2026-12-14/a4079a50/hero-poster.png" width="240" alt="在 ComfyUI 里用可灵 4.5 Preview（合作节点）"></a><br>
<b><a href="https://comfy.org/zh-CN/kling-4-5">在 ComfyUI 里用可灵 4.5 Preview（合作节点）</a></b><br>
ComfyUI 的可灵 4.5 Preview 合作节点说明：用文字或首尾帧生成 3–45 秒多镜头视频。中文链接是 ComfyUI 的中文介绍页。<br>
<sub>ComfyUI's guide to the Kling 4.5 Preview partner nodes: text or frames to 3–45 second multi-shot video.</sub><br>
<a href="https://www.comfy.org">@ComfyUI</a>
<br><a href="https://comfy.org/zh-CN/kling-4-5">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="web-kling-4-5-preview-on-replicate"></a>
<a href="https://replicate.com/kwaivgi/kling-v4.5-preview"><img src="https://og-api.replicateassets.com/api/models/kwaivgi/kling-v4.5-preview" width="240" alt="Replicate 上的可灵 4.5 Preview"></a><br>
<b><a href="https://replicate.com/kwaivgi/kling-v4.5-preview">Replicate 上的可灵 4.5 Preview</a></b><br>
通过 Replicate 的 API 调用可灵 4.5 Preview：文字或首尾帧生成最长 45 秒视频，带多语种对白、音乐和音效。<br>
<sub>Run Kling 4.5 Preview through Replicate's API: up to 45 seconds with multilingual dialogue, music and sound, from text or start and end frames.</sub><br>
<a href="https://replicate.com/kwaivgi">@kwaivgi on Replicate</a>
<br><a href="https://replicate.com/kwaivgi/kling-v4.5-preview">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="web-kling-ai-agent-skills-with-kling-4-5-preview-examples"></a>
<a href="https://github.com/klingai-tech/skills"><img src="https://opengraph.githubassets.com/5c37b729d42a89afdb0c9463b6269fc79dd258709970ddd24f0cbb7038043a40/klingai-tech/skills" width="240" alt="可灵官方 Agent Skills（含 4.5 Preview 示例）"></a><br>
<b><a href="https://github.com/klingai-tech/skills">可灵官方 Agent Skills（含 4.5 Preview 示例）</a></b><br>
可灵给编程 Agent 用的 Skills 仓库，涵盖图像、视频和音频生成，包括可灵 4.5 Preview 的 480p 草稿转 1080p 成片。<br>
<sub>Kling's skills repo for coding agents, covering image, video and audio generation, including Kling 4.5 Preview with 480p draft to 1080p final.</sub><br>
<a href="https://github.com/klingai-tech">@klingai-tech</a>
<br><a href="https://github.com/klingai-tech/skills">原帖</a> · 2026-12-14
</td>
</tr>
</table>

[全部 10 条](works/tools-platforms.zh-CN.md)

<a id="community"></a>

## 新闻与社区

新闻报道和社区讨论。 这里先列 2 条，共 2 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="web-kling-4-5-preview-released-45-seconds-480p-draft-18-new-dial"></a>
<a href="https://www.cined.com/kling-4-5-preview-released-45-second-generations-480p-draft-mode-18-new-dialogue-languages"><img src="https://www.cined.com/content/uploads/2026/12/kling-4-5-preview-featured-dominoes-kling.jpg" width="240" alt="可灵 4.5 Preview 发布：45 秒、480p 草稿、新增 18 种对白语言（CineD）"></a><br>
<b><a href="https://www.cined.com/kling-4-5-preview-released-45-second-generations-480p-draft-mode-18-new-dialogue-languages">可灵 4.5 Preview 发布：45 秒、480p 草稿、新增 18 种对白语言（CineD）</a></b><br>
CineD 的发布报道：45 秒带声音、更便宜的 480p 草稿、16000 tokens 提示词、运镜更稳，对白新增 18 种语言。<br>
<sub>CineD's launch coverage: 45 seconds with sound, cheaper 480p Draft Mode, 16,000-token prompts, steadier camera moves and dialogue in 18 more languages.</sub><br>
<a href="https://www.cined.com">@CineD (Nino Leitner)</a>
<br><a href="https://www.cined.com/kling-4-5-preview-released-45-second-generations-480p-draft-mode-18-new-dialogue-languages">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="web-kling-launches-4-5-preview-with-45-second-videos-and-draft-m"></a>
<a href="https://technode.com/2026/12/15/kling-launches-4-5-preview-with-45-second-videos-and-lower-cost-draft-mode"><img src="https://i0.wp.com/technode.com/wp-content/uploads/2026/12/kling-45-preview-interface-scaled.png?fit=2560%2C1355&amp;ssl=1" width="240" alt="可灵发布 4.5 Preview：45 秒视频和低价草稿模式（TechNode）"></a><br>
<b><a href="https://technode.com/2026/12/15/kling-launches-4-5-preview-with-45-second-videos-and-lower-cost-draft-mode">可灵发布 4.5 Preview：45 秒视频和低价草稿模式（TechNode）</a></b><br>
发布新闻：支持最长 45 秒的文生视频和图生视频，草稿模式可先用更便宜的 480p 预览。<br>
<sub>News report on the launch: text-to-video and image-to-video up to 45 seconds, and Draft Mode for cheaper 480p previews.</sub><br>
<a href="https://technode.com">@TechNode</a>
<br><a href="https://technode.com/2026/12/15/kling-launches-4-5-preview-with-45-second-videos-and-lower-cost-draft-mode">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top"></td>
</tr>
</table>

[全部 2 条](works/community.zh-CN.md)

<a id="how-to-call"></a>

## 如何调用

- **可灵 App：** 最简单。直接用可灵网页端或桌面端，先用 480p 草稿模式试，满意的那条再出 1080p。
- **可灵 MCP、CLI 和 Skills：** 用可灵官方的 [Agent Skills](https://github.com/klingai-tech/skills) 接到编程 Agent。
- **官方 API：** 目前只对部分企业和开发者开放。计价见可灵 [API 视频计价文档](https://kling.ai/document-api/pricing/base/video.md)。
- **第三方平台：** [fal](https://fal.ai/kling-4.5)、[Replicate](https://replicate.com/kwaivgi/kling-v4.5-preview) 和 [ComfyUI 合作节点](https://docs.comfy.org/tutorials/partner-nodes/kling/kling-4-5-preview) 也已上架，参数以各自页面为准。
- **APIPod：** [APIPod](https://www.apipod.ai/models/kling-4.5) 已上架 Kling 4.5 Preview（beta），模型名是 `kling-4.5-preview-t2v`（文生视频）和 `kling-4.5-preview-i2v`（首尾帧图生视频）。视频是异步任务：先提交拿到 `task_id`，再轮询结果。

文生视频，先出 480p 草稿：

```bash
curl https://api.apipod.ai/v1/videos/generations \
  -H "Authorization: Bearer $APIPOD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "kling-4.5-preview-t2v",
    "prompt": "0-5s: wide shot of a rain-soaked night market, camera dollies forward. 5-15s: a street cook flips noodles in a burst of flame, sizzling sound, crowd chatter.",
    "duration": 15,
    "resolution": "480p",
    "aspect_ratio": "16:9"
  }'
```

把满意的草稿出成 1080p（提示词和时长自动沿用草稿）：

```bash
curl https://api.apipod.ai/v1/videos/generations \
  -H "Authorization: Bearer $APIPOD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "kling-4.5-preview-t2v",
    "draft_task_id": "<task_id of the 480p draft>",
    "resolution": "1080p"
  }'
```

图生视频，首帧必填、尾帧可选：

```bash
curl https://api.apipod.ai/v1/videos/generations \
  -H "Authorization: Bearer $APIPOD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "kling-4.5-preview-i2v",
    "prompt": "She turns toward the window, the camera slowly pushes in, soft rain on the glass.",
    "image_urls": ["https://example.com/first-frame.jpg", "https://example.com/last-frame.jpg"],
    "duration": 10,
    "resolution": "480p"
  }'
```

查询任务：

```bash
curl https://api.apipod.ai/v1/videos/status/<task_id> \
  -H "Authorization: Bearer $APIPOD_API_KEY"
```

`duration` 是 3 到 45 的整数秒；`resolution` 可选 `480p` 或 `1080p`。文生视频还能设 `aspect_ratio`（16:9、9:16、21:9、4:3、1:1、3:4 或 adaptive），图生视频的画幅跟随首帧。

<a id="contributing"></a>

## 贡献

欢迎 PR。每条都要有可访问的原始链接和作者署名，而且必须明确是用 Kling 4.5 / Kling 4.5 Preview 做的或与它有关。不收 NSFW、纯转发，也不收把旧版本作品冒充 4.5 的内容。完整规则：[CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。

<a id="license"></a>

## 许可证

[CC0 1.0](LICENSE)。目录文本进入公共领域；被链接的作品版权仍归原作者。
