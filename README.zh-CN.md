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

打斗、追逐、怪兽和战争等大动作场面。 这里先列 9 条，共 10 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-monster-attack-in-one-continuous-45-second-shot-59742484"></a>
<a href="https://x.com/Kling_ai/status/2132628290359742484"><img src="https://pbs.twimg.com/media/HZgzEFFaUAAbJYN.jpg" width="240" alt="怪兽袭城：一镜到底 45 秒"></a><br>
<b><a href="https://x.com/Kling_ai/status/2132628290359742484">怪兽袭城：一镜到底 45 秒</a></b><br>
官方演示的怪兽袭城打斗：所有动作、反击和反应都在一次生成的 45 秒连续镜头里完成，没有切场。<br>
<sub>Kling's city-monster fight: every move, counterattack and reaction in a single 45-second generation with no scene change.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132628290359742484">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-football-close-up-into-a-wide-tracking-shot-41259105"></a>
<a href="https://x.com/Professor_134/status/2131652339241259105"><img src="https://pbs.twimg.com/amplify_video_thumb/2131652261302714368/img/beDU1ZxRI9--M9KQ.jpg" width="240" alt="足球：从特写切到大范围跟拍"></a><br>
<b><a href="https://x.com/Professor_134/status/2131652339241259105">足球：从特写切到大范围跟拍</a></b><br>
画面从紧凑特写直接转入沿球场的高速全景跟拍，作者拿镜头控制和 Seedance 2.5 作比。<br>
<sub>The clip goes from a tight close-up into a fast wide tracking shot down the pitch; the author compares the camera control to Seedance 2.5.</sub><br>
<a href="https://x.com/Professor_134">@Professor_134</a>
<br><a href="https://x.com/Professor_134/status/2131652339241259105">原帖</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="x-vertical-action-cam-one-take-48523365"></a>
<a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365"><img src="https://pbs.twimg.com/amplify_video_thumb/2131270604729044992/img/e4VjJZmuh_Fu89oK.jpg" width="240" alt="竖屏运动相机视角一镜到底"></a><br>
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
<a id="x-cyberpunk-test-at-45-seconds-1080p-60191238"></a>
<a href="https://x.com/OrctonAI/status/2131813447860191238"><img src="https://pbs.twimg.com/amplify_video_thumb/2131812650052943872/img/anMyPqsfvulPmzbd.jpg" width="240" alt="赛博朋克测试：45 秒 1080p"></a><br>
<b><a href="https://x.com/OrctonAI/status/2131813447860191238">赛博朋克测试：45 秒 1080p</a></b><br>
OrctonAI 的赛博朋克测试，1080p 共 45 秒，作者认为动作、一致性和声音都比旧版本强。<br>
<sub>OrctonAI's cyberpunk test, 45 seconds at 1080p, noting better action, consistency and sound than earlier versions.</sub><br>
<a href="https://x.com/OrctonAI">@OrctonAI</a>
<br><a href="https://x.com/OrctonAI/status/2131813447860191238">原帖</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="x-boxing-ring-fight-scene-40727722"></a>
<a href="https://x.com/ojiji2025/status/2131707378940727722"><img src="https://pbs.twimg.com/amplify_video_thumb/2131707279070339072/img/cxUTbe-7c0eCQ2Ro.jpg" width="240" alt="拳台对打场景"></a><br>
<b><a href="https://x.com/ojiji2025/status/2131707378940727722">拳台对打场景</a></b><br>
作者的第二支 4.5 Preview 作品，把两名拳手放进拳台，看模型怎么处理对打。<br>
<sub>The author's second Kling 4.5 Preview video puts two fighters in a boxing ring to see how it handles a fight.</sub><br>
<a href="https://x.com/ojiji2025">@ojiji2025</a>
<br><a href="https://x.com/ojiji2025/status/2131707378940727722">原帖</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="x-two-dragons-battle-in-light-and-darkness-49063837"></a>
<a href="https://x.com/renataro9/status/2131296117749063837"><img src="https://pbs.twimg.com/amplify_video_thumb/2131294804344717312/img/GOtKegdW_rXrWpRc.jpg" width="240" alt="光与暗的双龙大战"></a><br>
<b><a href="https://x.com/renataro9/status/2131296117749063837">光与暗的双龙大战</a></b><br>
抢先体验作品：两条巨龙交战。作者称赞鳞片质感和流畅动作，并在评论区放了 4.0 版本对比。<br>
<sub>An early-access test of two giant dragons fighting; the author praises the scale texture and smooth motion and posts a Kling 4.0 version in the replies for comparison.</sub><br>
<a href="https://x.com/renataro9">@renataro9</a>
<br><a href="https://x.com/renataro9/status/2131296117749063837">原帖</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-korean-style-action-film-in-one-text-to-video-pass-86328885"></a>
<a href="https://x.com/agi_aibusi/status/2131699087586328885"><img src="https://pbs.twimg.com/media/HZVSKEZaQAAMC7M.jpg" width="240" alt="一次文生视频出的韩式动作片"></a><br>
<b><a href="https://x.com/agi_aibusi/status/2131699087586328885">一次文生视频出的韩式动作片</a></b><br>
纯文字一次生成 45 秒。作者说慢动作打斗和被水打湿的效果比以前好，并在串里贴出完整提示词。<br>
<sub>45 seconds of text-to-video in one shot. The author notes better slow-motion action and wet surfaces, and posts the full prompt in the thread.</sub><br>
<a href="https://x.com/agi_aibusi">@agi_aibusi</a>
<br><a href="https://x.com/agi_aibusi/status/2131699087586328885">原帖</a> · 2026-12-12
<br><a href="works/prompts.zh-CN.md#x-korean-style-action-film-in-one-text-to-video-pass-86328885">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-wuxia-sword-fight-test-74166987"></a>
<a href="https://x.com/WuxiaRocks/status/2131636748774166987"><img src="https://pbs.twimg.com/amplify_video_thumb/2131636492430925824/img/PqdiGcNMknIEkcHo.jpg" width="240" alt="武侠打斗测试"></a><br>
<b><a href="https://x.com/WuxiaRocks/status/2131636748774166987">武侠打斗测试</a></b><br>
WuxiaRocks 在抢先体验期再做了一段武侠打斗，作者说模型对打斗提示词跟得很紧。<br>
<sub>WuxiaRocks runs another wuxia fight through Kling 4.5 Preview during early access and says it follows the fight prompt closely.</sub><br>
<a href="https://x.com/WuxiaRocks">@WuxiaRocks</a>
<br><a href="https://x.com/WuxiaRocks/status/2131636748774166987">原帖</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="x-two-level-market-chase-compared-with-kling-4-and-seedance-73935706"></a>
<a href="https://x.com/shikoba_86/status/2131401051873935706"><img src="https://pbs.twimg.com/amplify_video_thumb/2131400881190866945/img/Ry1xyW-iFMNykVv-.jpg" width="240" alt="双层市场追逐戏，对比可灵 4 和 Seedance"></a><br>
<b><a href="https://x.com/shikoba_86/status/2131401051873935706">双层市场追逐戏，对比可灵 4 和 Seedance</a></b><br>
逃跑者走坡道、追击者走楼梯抄近路。作者把四个版本放在一起比较，认为 4.5 Preview 能在同一画面里交代清楚两条路线；这条是 480p 草稿。<br>
<sub>A runner takes the ramp while the pursuer takes the stairs. The author compares four takes and says 4.5 Preview keeps both routes readable in one frame; this take was made in 480p…</sub><br>
<a href="https://x.com/shikoba_86">@shikoba_86</a>
<br><a href="https://x.com/shikoba_86/status/2131401051873935706">原帖</a> · 2026-12-11
</td>
</tr>
</table>

[全部 10 条](works/cases-action.zh-CN.md)

<a id="cases-animation"></a>

### 热门案例：动漫与动画

动漫、2D、定格和风格化动画。 这里先列 9 条，共 19 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-line-art-character-keeps-its-style-while-acting-59393914"></a>
<a href="https://x.com/nbykos/status/2131285748259393914"><img src="https://pbs.twimg.com/amplify_video_thumb/2131285615346163712/img/j2J1YFLfzb5i0OLi.jpg" width="240" alt="线稿角色保持画风、表情细腻"></a><br>
<b><a href="https://x.com/nbykos/status/2131285748259393914">线稿角色保持画风、表情细腻</a></b><br>
nbykos 的片段里，简洁线稿风格始终没走样，角色表情一点点细腻变化。<br>
<sub>nbykos's clip keeps a simple line-art style intact while the character's expressions shift in small steps.</sub><br>
<a href="https://x.com/nbykos">@nbykos</a>
<br><a href="https://x.com/nbykos/status/2131285748259393914">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027"></a>
<a href="https://x.com/pt5films/status/2132859394400383027"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2132859274669789184/pu/img/Cny1307uKQgkyh69.jpg" width="240" alt="芬国昐对决魔苟斯：一次生成 39 个镜头"></a><br>
<b><a href="https://x.com/pt5films/status/2132859394400383027">芬国昐对决魔苟斯：一次生成 39 个镜头</a></b><br>
用水墨动漫风格演绎托尔金笔下的决斗：一次生成 45 秒、39 个镜头。作者在串里讲了首尾帧的思路并给出完整提示词。<br>
<sub>An ink-style anime take on Tolkien's duel: 45 seconds and 39 cuts from one generation, with a thread on start/end frames and the full prompt.</sub><br>
<a href="https://x.com/pt5films">@pt5films</a>
<br><a href="https://x.com/pt5films/status/2132859394400383027">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-cat-agent-mission-complete-07332050"></a>
<a href="https://x.com/h64g_/status/2131573656107332050"><img src="https://pbs.twimg.com/amplify_video_thumb/2131571888363368448/img/uEbl_soYEcyt_-LT.jpg" width="240" alt="猫咪特工：「任务完成」"></a><br>
<b><a href="https://x.com/h64g_/status/2131573656107332050">猫咪特工：「任务完成」</a></b><br>
一段动漫小品，台词有「任务完成」「喵」「那我们逃吧？」，作者对效果很意外。<br>
<sub>A short anime skit with lines like &quot;Mission complete&quot;, &quot;Nya&quot; and &quot;Shall we run?&quot;; the author is surprised by how good it is.</sub><br>
<a href="https://x.com/h64g_">@h64g_</a>
<br><a href="https://x.com/h64g_/status/2131573656107332050">原帖</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-expressive-eyes-in-an-anime-close-up-18117801"></a>
<a href="https://x.com/nbykos/status/2131291897218117801"><img src="https://pbs.twimg.com/amplify_video_thumb/2131291620859625472/img/hg16I8lLKgmQIi1q.jpg" width="240" alt="动漫特写里的眼神戏"></a><br>
<b><a href="https://x.com/nbykos/status/2131291897218117801">动漫特写里的眼神戏</a></b><br>
一段专门看眼睛动画和眼神表现的短测试。<br>
<sub>A short study of eye animation and expression in Kling 4.5 Preview.</sub><br>
<a href="https://x.com/nbykos">@nbykos</a>
<br><a href="https://x.com/nbykos/status/2131291897218117801">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-animation-that-looks-like-a-3d-render-88330094"></a>
<a href="https://x.com/nbykos/status/2131304368188330094"><img src="https://pbs.twimg.com/amplify_video_thumb/2131304027271131137/img/GhSO8Nmbe39vHIBp.jpg" width="240" alt="像 3D 渲染出来的动画"></a><br>
<b><a href="https://x.com/nbykos/status/2131304368188330094">像 3D 渲染出来的动画</a></b><br>
nbykos 发问「到底哪里像视频生成」，因为动作看起来很像 3D 动画管线做的。<br>
<sub>nbykos asks which part is video generation at all, because the motion reads like a 3D animation pipeline.</sub><br>
<a href="https://x.com/nbykos">@nbykos</a>
<br><a href="https://x.com/nbykos/status/2131304368188330094">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-twilight-exorcist-kunoichi-45-seconds-of-anime-action-81310390"></a>
<a href="https://x.com/towya_aillust/status/2131720079981310390"><img src="https://pbs.twimg.com/amplify_video_thumb/2131719539339730944/img/HVzn0UjOm_64WRqt.jpg" width="240" alt="宵闇祓忍：45 秒动漫动作戏"></a><br>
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
<a id="x-atmospheric-art-from-text-alone-44479285"></a>
<a href="https://x.com/studio_oneroom/status/2131910919844479285"><img src="https://pbs.twimg.com/amplify_video_thumb/2131910843386437632/img/hCcF9C1IZktE6KSZ.jpg" width="240" alt="只用文字生成的氛围画面"></a><br>
<b><a href="https://x.com/studio_oneroom/status/2131910919844479285">只用文字生成的氛围画面</a></b><br>
不用任何参考图的文生视频，作者对画面本身的美感很惊喜。<br>
<sub>Text-to-video with no reference image; the author is impressed by how good the picture itself looks.</sub><br>
<a href="https://x.com/studio_oneroom">@studio_oneroom</a>
<br><a href="https://x.com/studio_oneroom/status/2131910919844479285">原帖</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="x-busy-scene-where-objects-stay-intact-36572496"></a>
<a href="https://x.com/nbykos/status/2131302528436572496"><img src="https://pbs.twimg.com/amplify_video_thumb/2131301948288831488/img/4D6AuS_r_HLeLmza.jpg" width="240" alt="物体交错也不糊成一团"></a><br>
<b><a href="https://x.com/nbykos/status/2131302528436572496">物体交错也不糊成一团</a></b><br>
作者指出，就算动作很多、物体互相交错，角色和物体也没有糊在一起。<br>
<sub>The author notes that even with lots of overlapping motion, characters and objects don't melt into each other.</sub><br>
<a href="https://x.com/nbykos">@nbykos</a>
<br><a href="https://x.com/nbykos/status/2131302528436572496">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-a-paper-character-who-wants-a-third-dimension-97796275"></a>
<a href="https://x.com/ozansihay/status/2132192164897796275"><img src="https://pbs.twimg.com/amplify_video_thumb/2132191654819880960/img/6M0EilzWHQnRQpEA.jpg" width="240" alt="想变成立体的纸片人"></a><br>
<b><a href="https://x.com/ozansihay/status/2132192164897796275">想变成立体的纸片人</a></b><br>
土耳其创作者 ozansihay 的 1080p 测试：一个 2D 纸片人想获得第三维度的小故事。<br>
<sub>Turkish creator ozansihay tells the story of a 2D paper character reaching for 3D, part of his 1080p tests.</sub><br>
<a href="https://x.com/ozansihay">@ozansihay</a>
<br><a href="https://x.com/ozansihay/status/2132192164897796275">原帖</a> · 2026-12-14
</td>
</tr>
</table>

[全部 19 条](works/cases-animation.zh-CN.md)

<a id="cases-cinematic"></a>

### 热门案例：电影感叙事

短片、对白戏、预告片和一镜到底的叙事。 这里先列 9 条，共 25 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-chinese-creator-following-intent-then-going-further-16296730"></a>
<a href="https://x.com/niulaibaola/status/2132334738216296730"><img src="https://pbs.twimg.com/amplify_video_thumb/2132334420099305472/img/RwGUqfPMBuVIYepN.jpg" width="240" alt="中文创作者：听懂意图，还能多给一点"></a><br>
<b><a href="https://x.com/niulaibaola/status/2132334738216296730">中文创作者：听懂意图，还能多给一点</a></b><br>
作者认为 4.5 Preview 不只听话，还会在镜头调度、动作设计和视觉上给出超出预期的发挥。<br>
<sub>The author says 4.5 Preview not only follows the prompt but adds its own ideas in blocking, action design and visuals.</sub><br>
<a href="https://x.com/niulaibaola">@niulaibaola</a>
<br><a href="https://x.com/niulaibaola/status/2132334738216296730">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="x-astronaut-before-a-vast-alien-organism-54768841"></a>
<a href="https://x.com/Alin_Reaper05/status/2131407100454768841"><img src="https://pbs.twimg.com/amplify_video_thumb/2131406498903310337/img/0RQB_aux0mHxQa3T.jpg" width="240" alt="宇航员面对巨大的外星生物"></a><br>
<b><a href="https://x.com/Alin_Reaper05/status/2131407100454768841">宇航员面对巨大的外星生物</a></b><br>
科幻场景：地下洞穴里，一名宇航员独自面对巨大的外星生物。作者在回复里贴出了提示词。<br>
<sub>A sci-fi scene of a lone astronaut in a subterranean chamber; the author posts the prompt in the replies.</sub><br>
<a href="https://x.com/Alin_Reaper05">@Alin_Reaper05</a>
<br><a href="https://x.com/Alin_Reaper05/status/2131407100454768841">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-astronaut-before-a-vast-alien-organism-54768841">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-the-little-cat-who-saved-a-baby-42449289"></a>
<a href="https://x.com/HeyZoyaKhan/status/2131389333542449289"><img src="https://pbs.twimg.com/amplify_video_thumb/2131389277636620288/img/3Erd1todOqBPb7tv.jpg" width="240" alt="小猫救婴儿"></a><br>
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
<a href="https://x.com/dvorahfr/status/2132812120828092674"><img src="https://pbs.twimg.com/amplify_video_thumb/2132811649761386496/img/pyfeYyfZbF4CaEYI.jpg" width="240" alt="欢迎来到蒸汽朋克之城"></a><br>
<b><a href="https://x.com/dvorahfr/status/2132812120828092674">欢迎来到蒸汽朋克之城</a></b><br>
一条提示词生成的 45 秒文生视频，没有剪辑。<br>
<sub>45 seconds of text-to-video from one prompt, unedited.</sub><br>
<a href="https://x.com/dvorahfr">@dvorahfr</a>
<br><a href="https://x.com/dvorahfr/status/2132812120828092674">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-first-video-image-quality-and-emotion-32658042"></a>
<a href="https://x.com/MayorKingAI/status/2132224524632658042"><img src="https://pbs.twimg.com/amplify_video_thumb/2132224253122453504/img/iZS1D6smzfww3Qtq.jpg" width="240" alt="第一支作品：画质和情绪表达"></a><br>
<b><a href="https://x.com/MayorKingAI/status/2132224524632658042">第一支作品：画质和情绪表达</a></b><br>
MayorKingAI 的第一支 4.5 Preview 作品，他看重画质、对提示词的遵循和角色情绪的自然程度。<br>
<sub>MayorKingAI's first 4.5 Preview video; he points to image quality, prompt adherence and how naturally characters show emotion.</sub><br>
<a href="https://x.com/MayorKingAI">@MayorKingAI</a>
<br><a href="https://x.com/MayorKingAI/status/2132224524632658042">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182"></a>
<a href="https://x.com/umesh_ai/status/2131292990962549182"><img src="https://pbs.twimg.com/amplify_video_thumb/2131292781561966592/img/n02GfH8MEuXmhGvs.jpg" width="240" alt="孩子、修枝剪和巨大的树影"></a><br>
<b><a href="https://x.com/umesh_ai/status/2131292990962549182">孩子、修枝剪和巨大的树影</a></b><br>
15 秒的诗意实验：孩子刚要剪小树苗的枝，巨大树影里对应的枝先掉了下来。提示词就在帖子里。<br>
<sub>A 15-second poetic experiment: cutting a sapling's branch makes its huge shadow lose a branch first. The prompt is in the post.</sub><br>
<a href="https://x.com/umesh_ai">@umesh_ai</a>
<br><a href="https://x.com/umesh_ai/status/2131292990962549182">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182">提示词全文</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-multi-shot-sequence-from-one-prompt-no-edits-77855826"></a>
<a href="https://x.com/ozansihay/status/2131336400477855826"><img src="https://pbs.twimg.com/amplify_video_thumb/2131335848859783168/img/NIWzqF9x5S90glnh.jpg" width="240" alt="一条提示词生成多镜头，不剪辑"></a><br>
<b><a href="https://x.com/ozansihay/status/2131336400477855826">一条提示词生成多镜头，不剪辑</a></b><br>
ozansihay 展示的是一次生成、未剪辑的成片，里面有多个镜头和机位。<br>
<sub>ozansihay shows a single run with several shots and camera angles, unedited.</sub><br>
<a href="https://x.com/ozansihay">@ozansihay</a>
<br><a href="https://x.com/ozansihay/status/2131336400477855826">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-early-test-a-step-up-from-4-0-with-draft-mode-56852950"></a>
<a href="https://x.com/AI__TSUBAKI/status/2131282292756852950"><img src="https://pbs.twimg.com/amplify_video_thumb/2131281123074596865/img/PV_uZwrfHoBNH2du.jpg" width="240" alt="早期测试：比 4.0 明显进步，附草稿模式"></a><br>
<b><a href="https://x.com/AI__TSUBAKI/status/2131282292756852950">早期测试：比 4.0 明显进步，附草稿模式</a></b><br>
AI__TSUBAKI 认为画质比 4.0 明显提升，并介绍了先出 480p 草稿再出 1080p 的流程。<br>
<sub>AI__TSUBAKI calls it a clear quality jump from 4.0 and explains the 480p draft then 1080p render flow.</sub><br>
<a href="https://x.com/AI__TSUBAKI">@AI__TSUBAKI</a>
<br><a href="https://x.com/AI__TSUBAKI/status/2131282292756852950">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-santa-black-returns-for-the-holidays-50770532"></a>
<a href="https://x.com/Diesol/status/2131569913550770532"><img src="https://pbs.twimg.com/amplify_video_thumb/2131569809397800960/img/whxWDRHfmTrMfARV.jpg" width="240" alt="黑人圣诞老人回来了"></a><br>
<b><a href="https://x.com/Diesol/status/2131569913550770532">黑人圣诞老人回来了</a></b><br>
Diesol 用一次 45 秒生成，延续他每年节日都做的黑人圣诞老人故事。<br>
<sub>Diesol brings back his holiday Santa Black story in one 45-second generation.</sub><br>
<a href="https://x.com/Diesol">@Diesol</a>
<br><a href="https://x.com/Diesol/status/2131569913550770532">原帖</a> · 2026-12-12
</td>
</tr>
</table>

[全部 25 条](works/cases-cinematic.zh-CN.md)

<a id="cases-music"></a>

### 热门案例：音乐与口型

MV、唱歌和口型同步。 这里先列 5 条，共 5 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-s-o-d-a-a-native-45-second-music-video-49307525"></a>
<a href="https://x.com/Kling_ai/status/2132520998549307525"><img src="https://pbs.twimg.com/media/HZgSQDSb0AAdVgs.jpg" width="240" alt="S-O-D-A：原生 45 秒 MV"></a><br>
<b><a href="https://x.com/Kling_ai/status/2132520998549307525">S-O-D-A：原生 45 秒 MV</a></b><br>
官方一次生成的 MV，音乐、多语种演唱、表演和口型同步都在这一条里。<br>
<sub>Kling's MV made in one generation, including the music, multilingual vocals, performance and lip sync.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132520998549307525">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-lip-sync-with-the-lyrics-written-into-the-prompt-83996543"></a>
<a href="https://x.com/miilesus/status/2131785424183996543"><img src="https://pbs.twimg.com/amplify_video_thumb/2131785195787358208/img/qyAre_sS_02I7E4-.jpg" width="240" alt="把歌词写进提示词的对口型"></a><br>
<b><a href="https://x.com/miilesus/status/2131785424183996543">把歌词写进提示词的对口型</a></b><br>
图用 Midjourney V9，提示词用 GPT-6.3 Astra，视频用可灵 4.5 Preview；歌词直接写在提示词里。<br>
<sub>Image from Midjourney V9, prompt from GPT-6.3 Astra, video from Kling 4.5 Preview; the lyrics are in the prompt.</sub><br>
<a href="https://x.com/miilesus">@miilesus</a>
<br><a href="https://x.com/miilesus/status/2131785424183996543">原帖</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="x-street-dance-music-video-68645842"></a>
<a href="https://x.com/thetripathi58/status/2131753198268645842"><img src="https://pbs.twimg.com/amplify_video_thumb/2131753146464841728/img/t9inXBeJWIAnl-YW.jpg" width="240" alt="街舞 MV"></a><br>
<b><a href="https://x.com/thetripathi58/status/2131753198268645842">街舞 MV</a></b><br>
街舞动作配合有节奏的运镜和顺滑转场。<br>
<sub>Street-dance moves with rhythmic camera movement and smooth transitions.</sub><br>
<a href="https://x.com/thetripathi58">@thetripathi58</a>
<br><a href="https://x.com/thetripathi58/status/2131753198268645842">原帖</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-lyrics-it-wrote-on-its-own-42965885"></a>
<a href="https://x.com/azed_ai/status/2131881714242965885"><img src="https://pbs.twimg.com/amplify_video_thumb/2131881638544240640/img/AB9-TqioUgVSxB5x.jpg" width="240" alt="没写歌词它也唱了"></a><br>
<b><a href="https://x.com/azed_ai/status/2131881714242965885">没写歌词它也唱了</a></b><br>
azed_ai 说片中的歌词并没有写在提示词里。<br>
<sub>azed_ai says the clip's song lyrics were not in the prompt.</sub><br>
<a href="https://x.com/azed_ai">@azed_ai</a>
<br><a href="https://x.com/azed_ai/status/2131881714242965885">原帖</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="x-30-second-clip-music-added-with-astra-and-yue-30103531"></a>
<a href="https://x.com/opener_ai/status/2132013361030103531"><img src="https://pbs.twimg.com/amplify_video_thumb/2132012251892858880/img/TkNzjWEkxQpwCQQu.jpg" width="240" alt="30 秒片段，配乐用 Astra 和 YuE 补"></a><br>
<b><a href="https://x.com/opener_ai/status/2132013361030103531">30 秒片段，配乐用 Astra 和 YuE 补</a></b><br>
作者先用提示词生成 30 秒视频，再让 GPT-6.3 Astra 写配套音乐，用 ComfyUI 里的 YuE 生成音轨。<br>
<sub>The author generates a 30-second clip from a prompt, then asks GPT-6.3 Astra for matching music and renders it with YuE in ComfyUI.</sub><br>
<a href="https://x.com/opener_ai">@opener_ai</a>
<br><a href="https://x.com/opener_ai/status/2132013361030103531">原帖</a> · 2026-12-13
</td>
<td width="33%" valign="top"></td>
</tr>
</table>

[全部 5 条](works/cases-music.zh-CN.md)

<a id="cases-creative"></a>

### 热门案例：文字、风格与创意

文字渲染、Logo 动画、画风保持等创意用法。 这里先列 5 条，共 5 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-realistic-paws-and-fur-in-motion-93212287"></a>
<a href="https://x.com/jessicaonweb/status/2132563790793212287"><img src="https://pbs.twimg.com/amplify_video_thumb/2132563713748086785/img/K3oa-g_hFu2LfDpM.jpg" width="240" alt="爪子落地和毛发运动很真实"></a><br>
<b><a href="https://x.com/jessicaonweb/status/2132563790793212287">爪子落地和毛发运动很真实</a></b><br>
在 Higgsfield 上的测试：看爪子着地、毛发运动和整体动物动作。<br>
<sub>A test on Higgsfield: paw contact with the ground, fur movement and overall animal motion.</sub><br>
<a href="https://x.com/jessicaonweb">@jessicaonweb</a>
<br><a href="https://x.com/jessicaonweb/status/2132563790793212287">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-we-love-cats-09529057"></a>
<a href="https://x.com/keshiAIart/status/2133171658609529057"><img src="https://pbs.twimg.com/amplify_video_thumb/2132873782541115398/img/sF2Xvx7w4EdFLvUo.jpg" width="240" alt="我们爱猫"></a><br>
<b><a href="https://x.com/keshiAIart/status/2133171658609529057">我们爱猫</a></b><br>
keshiAIart 用可灵 4.5 Preview 做的猫咪短片，配文「我们爱猫！」。<br>
<sub>keshiAIart's cat clip made with Kling 4.5 Preview, captioned &quot;We love cats!&quot;</sub><br>
<a href="https://x.com/keshiAIart">@keshiAIart</a>
<br><a href="https://x.com/keshiAIart/status/2133171658609529057">原帖</a> · 2026-12-16
</td>
<td width="33%" valign="top">
<a id="x-title-logo-animation-05653812"></a>
<a href="https://x.com/naoyuki_okada/status/2131310933905653812"><img src="https://pbs.twimg.com/amplify_video_thumb/2131310257708433408/img/8RaYK2HPu3zHEOzh.jpg" width="240" alt="标题 Logo 动画"></a><br>
<b><a href="https://x.com/naoyuki_okada/status/2131310933905653812">标题 Logo 动画</a></b><br>
naoyuki_okada 做了一段标题 Logo 动画，说简单的分步指示都被准确执行。<br>
<sub>naoyuki_okada makes a title logo animation and says simple staging instructions were followed exactly.</sub><br>
<a href="https://x.com/naoyuki_okada">@naoyuki_okada</a>
<br><a href="https://x.com/naoyuki_okada/status/2131310933905653812">原帖</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-graphic-magnific-one-images-style-kept-53233129"></a>
<a href="https://x.com/jerrod_lew/status/2132205597953233129"><img src="https://pbs.twimg.com/amplify_video_thumb/2132205178363559937/img/UvJqlOMtPt9zOZu0.jpg" width="240" alt="Magnific One 平面图，画风不走样"></a><br>
<b><a href="https://x.com/jerrod_lew/status/2132205597953233129">Magnific One 平面图，画风不走样</a></b><br>
jerrod_lew 用 Magnific One 做的平面风格图当输入，只给很少的文字也能保持原画风。<br>
<sub>jerrod_lew feeds graphic images from Magnific One and says the style holds with very little text guidance.</sub><br>
<a href="https://x.com/jerrod_lew">@jerrod_lew</a>
<br><a href="https://x.com/jerrod_lew/status/2132205597953233129">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="x-japanese-text-rendered-right-on-a-book-cover-14310771"></a>
<a href="https://x.com/os_shim/status/2131281035514310771"><img src="https://pbs.twimg.com/amplify_video_thumb/2131278381740335105/img/yR5yU0ehp7RfJ4zE.jpg" width="240" alt="书名日文也能写对"></a><br>
<b><a href="https://x.com/os_shim/status/2131281035514310771">书名日文也能写对</a></b><br>
未剪辑的 45 秒文生视频，作者说日语理解明显变好，没有参考图也把书名文字写对了。<br>
<sub>Unedited 45-second text-to-video; the author notes better Japanese understanding and an accurate book title without a reference image.</sub><br>
<a href="https://x.com/os_shim">@os_shim</a>
<br><a href="https://x.com/os_shim/status/2131281035514310771">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top"></td>
</tr>
</table>

[全部 5 条](works/cases-creative.zh-CN.md)

<a id="official"></a>

## 官方资源

可灵官方的帖子、页面和文档。 这里先列 6 条，共 8 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-launch-video-action-without-speed-ramps-81613928"></a>
<a href="https://x.com/Kling_ai/status/2132489260481613928"><img src="https://pbs.twimg.com/media/HZgxnqUaIAAe56k.jpg" width="240" alt="可灵 4.5 Preview 发布视频：不靠变速也有打击感"></a><br>
<b><a href="https://x.com/Kling_ai/status/2132489260481613928">可灵 4.5 Preview 发布视频：不靠变速也有打击感</a></b><br>
可灵官方发布帖：4.5 Preview 向订阅用户开放，API 只给部分企业和开发者，同时支持 MCP 和 CLI。配套短片主打闪避、击打和打斗编排。<br>
<sub>Kling's launch post: Kling 4.5 Preview opens to subscribers, with API access for select enterprise customers and developers plus MCP and CLI support. The reel focuses on dodges, h…</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132489260481613928">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-opens-to-all-creators-worldwide-73120079"></a>
<a href="https://x.com/Kling_ai/status/2133128956073120079"><img src="https://pbs.twimg.com/media/HZpjGo-WIAA14MS.jpg" width="240" alt="可灵 4.5 Preview 向全球创作者开放"></a><br>
<b><a href="https://x.com/Kling_ai/status/2133128956073120079">可灵 4.5 Preview 向全球创作者开放</a></b><br>
官方宣布 4.5 Preview 在网页端和桌面端对全球创作者开放，也能通过 MCP、CLI 和插件接入，手机 App 稍后上线。<br>
<sub>Kling says the preview is now available to all creators on web and desktop, reachable through MCP, CLI and plugins, with the mobile app to follow.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2133128956073120079">原帖</a> · 2026-12-16
</td>
<td width="33%" valign="top">
<a id="x-from-native-30s-to-native-45s-a-desktop-filmmaking-test-13412102"></a>
<a href="https://x.com/Kling_ai/status/2132853199413412102"><img src="https://pbs.twimg.com/media/HZkvWEOasAAlc4y.jpg" width="240" alt="从原生 30 秒到 45 秒：一段桌面短片实验"></a><br>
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
<a href="https://x.com/Kling_ai/status/2133040713600557369"><img src="https://pbs.twimg.com/media/HZoVDBCawAA0O98.jpg" width="240" alt="Draft Mode：先用 480p 试方向再出成片"></a><br>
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

[全部 8 条](works/official.zh-CN.md)

<a id="tutorials"></a>

## 教程与工作流

教程、工作流和上手指南。 这里先列 6 条，共 7 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-manga-page-to-anime-with-gpt-6-3-astra-and-kling-4-5-20409120"></a>
<a href="https://x.com/sulfursz/status/2132538983020409120"><img src="https://pbs.twimg.com/amplify_video_thumb/2132538836630814720/img/f1xoylILlVH6lMvM.jpg" width="240" alt="用 GPT-6.3 Astra 和可灵 4.5 把漫画页做成动画"></a><br>
<b><a href="https://x.com/sulfursz/status/2132538983020409120">用 GPT-6.3 Astra 和可灵 4.5 把漫画页做成动画</a></b><br>
五步工作流：先画原创漫画页，裁出首尾帧，写动作和声音，480p 打草稿，最后出 1080p。<br>
<sub>A five-step workflow: draw an original page, crop start and end frames, direct motion and sound, draft at 480p, then render 1080p.</sub><br>
<a href="https://x.com/sulfursz">@sulfursz</a>
<br><a href="https://x.com/sulfursz/status/2132538983020409120">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588"></a>
<a href="https://x.com/techhalla/status/2132623978258923588"><img src="https://pbs.twimg.com/amplify_video_thumb/2132621442839691264/img/2UonZmOqJ0Me1eB_.jpg" width="240" alt="在 Magnific 用可灵 4.5 Preview，附完整提示词"></a><br>
<b><a href="https://x.com/techhalla/status/2132623978258923588">在 Magnific 用可灵 4.5 Preview，附完整提示词</a></b><br>
techhalla 的串：在 Magnific 里使用，一条提示词，先 480p 草稿再 1080p，并附上 80 年代复古风的分时段提示词。<br>
<sub>techhalla's thread on using the model in Magnific: one prompt, 480p draft then 1080p, plus his timed prompt for a retro-1980s sequence.</sub><br>
<a href="https://x.com/techhalla">@techhalla</a>
<br><a href="https://x.com/techhalla/status/2132623978258923588">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-driving-kling-4-5-preview-over-mcp-from-codex-21780362"></a>
<a href="https://x.com/OrctonAI/status/2133156620221780362"><img src="https://pbs.twimg.com/amplify_video_thumb/2133154680544907264/img/nxvVntFUm59nHVVj.jpg" width="240" alt="在 Codex 里通过 MCP 调可灵 4.5 Preview"></a><br>
<b><a href="https://x.com/OrctonAI/status/2133156620221780362">在 Codex 里通过 MCP 调可灵 4.5 Preview</a></b><br>
OrctonAI 把可灵 MCP 接到 OpenAI Codex，在同一个对话里查余额、写提示词、出视频，并用 3×3 分镜当首帧。<br>
<sub>OrctonAI connects Kling's MCP to OpenAI Codex, checks balance, writes the prompt and generates in one chat, and uses a 3×3 storyboard as the first frame.</sub><br>
<a href="https://x.com/OrctonAI">@OrctonAI</a>
<br><a href="https://x.com/OrctonAI/status/2133156620221780362">原帖</a> · 2026-12-16
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="web-kling-4-5-preview-long-takes-frames-and-drafts-pika-learn"></a>
<a href="https://pika.art/learn/kling-4-5-preview-prompt-guide"><img src="https://pika.art/en/learn/kling-4-5-preview-prompt-guide/opengraph-image-1dz7z1?0579430eec9fe3ee" width="240" alt="可灵 4.5 Preview：长镜头、首尾帧和草稿（Pika 教程）"></a><br>
<b><a href="https://pika.art/learn/kling-4-5-preview-prompt-guide">可灵 4.5 Preview：长镜头、首尾帧和草稿（Pika 教程）</a></b><br>
讲如何在可灵 4.5 Preview 里调度长镜头、用首尾帧和草稿。<br>
<sub>A guide to directing long takes, first and last frames, and drafts in Kling 4.5 Preview.</sub><br>
<a href="https://pika.art">@Pika</a>
<br><a href="https://pika.art/learn/kling-4-5-preview-prompt-guide">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="web-prompting-kling-4-5-preview-runware-docs"></a>
<a href="https://runware.ai/docs/models/klingai-video-4-5-preview/guides/prompting"><img src="https://runware.ai/docs/assets/img/og/models/klingai-video-4-5-preview/guides/prompting.png" width="240" alt="可灵 4.5 Preview 提示词写法（Runware 文档）"></a><br>
<b><a href="https://runware.ai/docs/models/klingai-video-4-5-preview/guides/prompting">可灵 4.5 Preview 提示词写法（Runware 文档）</a></b><br>
讲怎么写提示词：可以只给故事梗概让模型自己拆镜头，也可以写带时间码、运镜、声音和排除项的详细脚本。<br>
<sub>How to write prompts, from a short story outline the model expands into shots to a timed brief with camera direction, sound and exclusions.</sub><br>
<a href="https://runware.ai">@Runware</a>
<br><a href="https://runware.ai/docs/models/klingai-video-4-5-preview/guides/prompting">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="web-how-to-use-kling-4-5-preview-in-keyframes"></a>
<a href="https://oakgen.ai/blog/kling-4-5-how-to-use"><img src="https://cdn.oakgen.ai/model-pages/kling-4-5-preview/cover-how-to-use.webp" width="240" alt="在关键帧模式里使用可灵 4.5 Preview"></a><br>
<b><a href="https://oakgen.ai/blog/kling-4-5-how-to-use">在关键帧模式里使用可灵 4.5 Preview</a></b><br>
第一支视频的上手步骤：在可灵网页端选关键帧模式和 4.5 Preview，先用 480p 试一段 15 秒，再决定哪条出 1080p。<br>
<sub>First-video walkthrough: pick Keyframes in Kling's web app, select Kling 4.5 Preview, try a 15-second scene in 480p, then decide which take to finish in 1080p.</sub><br>
<a href="https://oakgen.ai">@Oakgen.ai</a>
<br><a href="https://oakgen.ai/blog/kling-4-5-how-to-use">原帖</a> · 2026-12-16
</td>
</tr>
</table>

[全部 7 条](works/tutorials.zh-CN.md)

<a id="prompts"></a>

## 提示词

作者公开了提示词原文的作品。点开「提示词」可看全文。 这里先列 9 条，共 13 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027"></a>
<a href="https://x.com/pt5films/status/2132859394400383027"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2132859274669789184/pu/img/Cny1307uKQgkyh69.jpg" width="240" alt="芬国昐对决魔苟斯：一次生成 39 个镜头"></a><br>
<b><a href="https://x.com/pt5films/status/2132859394400383027">芬国昐对决魔苟斯：一次生成 39 个镜头</a></b><br>
用水墨动漫风格演绎托尔金笔下的决斗：一次生成 45 秒、39 个镜头。作者在串里讲了首尾帧的思路并给出完整提示词。<br>
<sub>An ink-style anime take on Tolkien's duel: 45 seconds and 39 cuts from one generation, with a thread on start/end frames and the full prompt.</sub><br>
<a href="https://x.com/pt5films">@pt5films</a>
<br><a href="https://x.com/pt5films/status/2132859394400383027">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-fingolfin-vs-morgoth-39-cuts-in-one-generation-00383027">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-astronaut-before-a-vast-alien-organism-54768841"></a>
<a href="https://x.com/Alin_Reaper05/status/2131407100454768841"><img src="https://pbs.twimg.com/amplify_video_thumb/2131406498903310337/img/0RQB_aux0mHxQa3T.jpg" width="240" alt="宇航员面对巨大的外星生物"></a><br>
<b><a href="https://x.com/Alin_Reaper05/status/2131407100454768841">宇航员面对巨大的外星生物</a></b><br>
科幻场景：地下洞穴里，一名宇航员独自面对巨大的外星生物。作者在回复里贴出了提示词。<br>
<sub>A sci-fi scene of a lone astronaut in a subterranean chamber; the author posts the prompt in the replies.</sub><br>
<a href="https://x.com/Alin_Reaper05">@Alin_Reaper05</a>
<br><a href="https://x.com/Alin_Reaper05/status/2131407100454768841">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-astronaut-before-a-vast-alien-organism-54768841">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-twilight-exorcist-kunoichi-45-seconds-of-anime-action-81310390"></a>
<a href="https://x.com/towya_aillust/status/2131720079981310390"><img src="https://pbs.twimg.com/amplify_video_thumb/2131719539339730944/img/HVzn0UjOm_64WRqt.jpg" width="240" alt="宵闇祓忍：45 秒动漫动作戏"></a><br>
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
<a id="x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182"></a>
<a href="https://x.com/umesh_ai/status/2131292990962549182"><img src="https://pbs.twimg.com/amplify_video_thumb/2131292781561966592/img/n02GfH8MEuXmhGvs.jpg" width="240" alt="孩子、修枝剪和巨大的树影"></a><br>
<b><a href="https://x.com/umesh_ai/status/2131292990962549182">孩子、修枝剪和巨大的树影</a></b><br>
15 秒的诗意实验：孩子刚要剪小树苗的枝，巨大树影里对应的枝先掉了下来。提示词就在帖子里。<br>
<sub>A 15-second poetic experiment: cutting a sapling's branch makes its huge shadow lose a branch first. The prompt is in the post.</sub><br>
<a href="https://x.com/umesh_ai">@umesh_ai</a>
<br><a href="https://x.com/umesh_ai/status/2131292990962549182">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-a-child-pruning-scissors-and-a-giant-shadow-tree-62549182">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-vertical-action-cam-one-take-48523365"></a>
<a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365"><img src="https://pbs.twimg.com/amplify_video_thumb/2131270604729044992/img/e4VjJZmuh_Fu89oK.jpg" width="240" alt="竖屏运动相机视角一镜到底"></a><br>
<b><a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365">竖屏运动相机视角一镜到底</a></b><br>
竖屏 9:16、按真实速度拍的 45 秒连续镜头，作者在回复里贴出完整提示词。<br>
<sub>A 45-second 9:16 continuous take at real-time speed. The author posts the full prompt in the replies.</sub><br>
<a href="https://x.com/seiiiiiiiiiiru">@seiiiiiiiiiiru</a>
<br><a href="https://x.com/seiiiiiiiiiiru/status/2131273255348523365">原帖</a> · 2026-12-11
<br><a href="works/prompts.zh-CN.md#x-vertical-action-cam-one-take-48523365">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588"></a>
<a href="https://x.com/techhalla/status/2132623978258923588"><img src="https://pbs.twimg.com/amplify_video_thumb/2132621442839691264/img/2UonZmOqJ0Me1eB_.jpg" width="240" alt="在 Magnific 用可灵 4.5 Preview，附完整提示词"></a><br>
<b><a href="https://x.com/techhalla/status/2132623978258923588">在 Magnific 用可灵 4.5 Preview，附完整提示词</a></b><br>
techhalla 的串：在 Magnific 里使用，一条提示词，先 480p 草稿再 1080p，并附上 80 年代复古风的分时段提示词。<br>
<sub>techhalla's thread on using the model in Magnific: one prompt, 480p draft then 1080p, plus his timed prompt for a retro-1980s sequence.</sub><br>
<a href="https://x.com/techhalla">@techhalla</a>
<br><a href="https://x.com/techhalla/status/2132623978258923588">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-kling-4-5-preview-on-magnific-with-a-full-prompt-58923588">提示词全文</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="x-the-last-summoning-cosmic-horror-ritual-34829537"></a>
<a href="https://x.com/techhalla/status/2132687098834829537"><img src="https://pbs.twimg.com/amplify_video_thumb/2132646096602038272/img/t4yBBIXTvlD7ikfP.jpg" width="240" alt="最后的召唤：宇宙恐怖仪式"></a><br>
<b><a href="https://x.com/techhalla/status/2132687098834829537">最后的召唤：宇宙恐怖仪式</a></b><br>
死灵法师的仪式唤醒了远比他强大的存在。完整提示词就在帖子里。<br>
<sub>A necromancer's ritual wakes something far bigger than him. The full prompt is in the post.</sub><br>
<a href="https://x.com/techhalla">@techhalla</a>
<br><a href="https://x.com/techhalla/status/2132687098834829537">原帖</a> · 2026-12-15
<br><a href="works/prompts.zh-CN.md#x-the-last-summoning-cosmic-horror-ritual-34829537">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-korean-style-action-film-in-one-text-to-video-pass-86328885"></a>
<a href="https://x.com/agi_aibusi/status/2131699087586328885"><img src="https://pbs.twimg.com/media/HZVSKEZaQAAMC7M.jpg" width="240" alt="一次文生视频出的韩式动作片"></a><br>
<b><a href="https://x.com/agi_aibusi/status/2131699087586328885">一次文生视频出的韩式动作片</a></b><br>
纯文字一次生成 45 秒。作者说慢动作打斗和被水打湿的效果比以前好，并在串里贴出完整提示词。<br>
<sub>45 seconds of text-to-video in one shot. The author notes better slow-motion action and wet surfaces, and posts the full prompt in the thread.</sub><br>
<a href="https://x.com/agi_aibusi">@agi_aibusi</a>
<br><a href="https://x.com/agi_aibusi/status/2131699087586328885">原帖</a> · 2026-12-12
<br><a href="works/prompts.zh-CN.md#x-korean-style-action-film-in-one-text-to-video-pass-86328885">提示词全文</a>
</td>
<td width="33%" valign="top">
<a id="x-every-door-opens-onto-a-different-place-91142508"></a>
<a href="https://x.com/eattheethos/status/2133014676091142508"><img src="https://pbs.twimg.com/amplify_video_thumb/2133013491309260800/img/H8ArhQZ5DzcYU1sE.jpg" width="240" alt="每扇门后都是另一个地方"></a><br>
<b><a href="https://x.com/eattheethos/status/2133014676091142508">每扇门后都是另一个地方</a></b><br>
不用首帧的文生视频：年轻女子追赶即将开走的火车，每穿过一扇门就到了另一个地方。很长的提示词在回复里。<br>
<sub>Text-to-video with no start frame: a young woman chases a departing train through doors that open onto different places. The long prompt is in the reply.</sub><br>
<a href="https://x.com/eattheethos">@eattheethos</a>
<br><a href="https://x.com/eattheethos/status/2133014676091142508">原帖</a> · 2026-12-16
<br><a href="works/prompts.zh-CN.md#x-every-door-opens-onto-a-different-place-91142508">提示词全文</a>
</td>
</tr>
</table>

[全部 13 条](works/prompts.zh-CN.md)

<a id="limits"></a>

## 局限与观察

目前能看到的局限、瑕疵和使用限制。 这里先列 3 条，共 3 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-2-5d-and-3d-styles-now-move-too-much-22298022"></a>
<a href="https://x.com/nbykos/status/2131298472322298022"><img src="https://pbs.twimg.com/amplify_video_thumb/2131298061301506048/img/Fk0ogEXb7LRXtNFN.jpg" width="240" alt="2.5D 和 3D 风格动得过头"></a><br>
<b><a href="https://x.com/nbykos/status/2131298472322298022">2.5D 和 3D 风格动得过头</a></b><br>
nbykos 发现简单线条角色更好控制，以前好用的 2.5D 和 3D 风格现在动得过头，可能和还是 Preview 有关。<br>
<sub>nbykos finds simple line characters easier, while 2.5D and 3D styles that used to be easy now move excessively, possibly because it's a preview.</sub><br>
<a href="https://x.com/nbykos">@nbykos</a>
<br><a href="https://x.com/nbykos/status/2131298472322298022">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-motion-glitches-that-look-like-broken-3d-77294407"></a>
<a href="https://x.com/nbykos/status/2131296003777294407"><img src="https://pbs.twimg.com/amplify_video_thumb/2131295546380083202/img/y_zmxUif9vDn-cR_.jpg" width="240" alt="像 3D 出错一样的动作瑕疵"></a><br>
<b><a href="https://x.com/nbykos/status/2131296003777294407">像 3D 出错一样的动作瑕疵</a></b><br>
作者指出某些瞬间（比如结尾手的抖动）很像 3D 管线出错时的样子。<br>
<sub>The author points to moments, like a trembling hand at the end, where the motion looks like a 3D pipeline glitch.</sub><br>
<a href="https://x.com/nbykos">@nbykos</a>
<br><a href="https://x.com/nbykos/status/2131296003777294407">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-45-seconds-and-draft-but-no-omni-yet-75759151"></a>
<a href="https://x.com/h64g_/status/2131305945875759151"><img src="https://pbs.twimg.com/amplify_video_thumb/2131305690409132032/img/UeAv47TJot688Hrt.jpg" width="240" alt="有 45 秒和草稿模式，但暂时没有 Omni"></a><br>
<b><a href="https://x.com/h64g_/status/2131305945875759151">有 45 秒和草稿模式，但暂时没有 Omni</a></b><br>
h64g_ 记录了先 480p 预览再出 1080p 的流程，同时指出暂时用不了 Omni 参考，只能用首尾帧。<br>
<sub>h64g_ notes the 480p preview then 1080p flow, and that Omni references weren't available yet; only first and last frames could be used.</sub><br>
<a href="https://x.com/h64g_">@h64g_</a>
<br><a href="https://x.com/h64g_/status/2131305945875759151">原帖</a> · 2026-12-11
</td>
</tr>
</table>

[全部 3 条](works/limits.zh-CN.md)

<a id="reviews-comparisons"></a>

## 评测、榜单与对比

评测、竞技场榜单，以及和其他视频模型的对比。 这里先列 9 条，共 11 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="x-1-in-animation-on-higgsfield-arena-34198809"></a>
<a href="https://x.com/higgsfield_ai/status/2132523225234198809"><img src="https://pbs.twimg.com/amplify_video_thumb/2132522403213586432/img/VIYb6cCQsonJbs3K.jpg" width="240" alt="Higgsfield 竞技场动画榜第一"></a><br>
<b><a href="https://x.com/higgsfield_ai/status/2132523225234198809">Higgsfield 竞技场动画榜第一</a></b><br>
Higgsfield 公布：4.5 Preview 首次上榜即为动画类第一，得分 1174，胜率 72.7%，比 HappyWan 高 81 分，依据是盲测投票。<br>
<sub>Higgsfield reports Kling 4.5 Preview debuting at #1 in Animation: score 1174, 72.7% win rate, 81 points over HappyWan, from blind votes.</sub><br>
<a href="https://x.com/higgsfield_ai">@higgsfield_ai</a>
<br><a href="https://x.com/higgsfield_ai/status/2132523225234198809">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-vs-happywan-78742485"></a>
<a href="https://x.com/imvn_noir/status/2131397105478742485"><img src="https://pbs.twimg.com/amplify_video_thumb/2131396895226662912/img/x5dyCOHe58M3qaBF.jpg" width="240" alt="可灵 4.5 Preview 对比 HappyWan"></a><br>
<b><a href="https://x.com/imvn_noir/status/2131397105478742485">可灵 4.5 Preview 对比 HappyWan</a></b><br>
两个模型同场对比的片段。<br>
<sub>A side-by-side clip of the two models.</sub><br>
<a href="https://x.com/imvn_noir">@imvn_noir</a>
<br><a href="https://x.com/imvn_noir/status/2131397105478742485">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-vs-happywan-45-seconds-each-71043613"></a>
<a href="https://x.com/JSFILMZ0412/status/2132591384771043613"><img src="https://pbs.twimg.com/amplify_video_thumb/2132590985309827072/img/b4CRy5Ag6h7473Uy.jpg" width="240" alt="可灵 4.5 对比 HappyWan：各 45 秒"></a><br>
<b><a href="https://x.com/JSFILMZ0412/status/2132591384771043613">可灵 4.5 对比 HappyWan：各 45 秒</a></b><br>
JSFILMZ0412 在 Higgsfield 上对比两者：2.5D 动漫打斗、纯文生视频和写实表演，还对比了 1080p 价格。<br>
<sub>JSFILMZ0412 compares them on Higgsfield across 2.5D anime fights, text-to-video and realistic acting, including 1080p pricing.</sub><br>
<a href="https://x.com/JSFILMZ0412">@JSFILMZ0412</a>
<br><a href="https://x.com/JSFILMZ0412/status/2132591384771043613">原帖</a> · 2026-12-15
</td>
</tr>
<tr>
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
<a href="https://x.com/GTOmindset/status/2132743272867217845"><img src="https://pbs.twimg.com/amplify_video_thumb/2132741541097861120/img/DITkqH5sWtJBDtzB.jpg" width="240" alt="动漫打斗成本：Seedance 2.0 对比可灵 4.5"></a><br>
<b><a href="https://x.com/GTOmindset/status/2132743272867217845">动漫打斗成本：Seedance 2.0 对比可灵 4.5</a></b><br>
作者称同一段打斗戏 Seedance 2.0 花了 28.69 美元，可灵 4.5 花了 8.27 美元，并认为可灵效果更好。<br>
<sub>The author reports $28.69 on Seedance 2.0 vs $8.27 on Kling 4.5 for the same fight scene, and prefers Kling's result.</sub><br>
<a href="https://x.com/GTOmindset">@GTOmindset</a>
<br><a href="https://x.com/GTOmindset/status/2132743272867217845">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-sports-anime-kling-4-5-vs-seedance-2-5-42507842"></a>
<a href="https://x.com/sunra_ai/status/2132795302742507842"><img src="https://pbs.twimg.com/amplify_video_thumb/2132734934410465280/img/lqSkX8qIoNtHoQiG.jpg" width="240" alt="运动番对比：可灵 4.5 和 Seedance 2.5"></a><br>
<b><a href="https://x.com/sunra_ai/status/2132795302742507842">运动番对比：可灵 4.5 和 Seedance 2.5</a></b><br>
Sunra 用同一个运动番挥棒场景，分别跑可灵 4.5 和 Seedance 2.5 做对比。<br>
<sub>Sunra runs the same sports-anime swing scene on Kling 4.5 and Seedance 2.5.</sub><br>
<a href="https://x.com/sunra_ai">@sunra_ai</a>
<br><a href="https://x.com/sunra_ai/status/2132795302742507842">原帖</a> · 2026-12-15
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="web-kling-4-5-preview-vs-4-0-with-identical-prompts-4-tasks-1080"></a>
<a href="https://note.com/akiyoshisanbass/n/nc1e3b8ca2f47"><img src="https://assets.st-note.com/production/uploads/images/348136036/rectangle_large_type_2_bd96b683f0ae1931891173daaa66c361.jpeg?fit=bounds&amp;quality=85&amp;width=1280" width="240" alt="同一提示词对比可灵 4.5 Preview 和 4.0（4 个任务，1080p）"></a><br>
<b><a href="https://note.com/akiyoshisanbass/n/nc1e3b8ca2f47">同一提示词对比可灵 4.5 Preview 和 4.0（4 个任务，1080p）</a></b><br>
同一张图、同一条提示词、1080p、一次出片。两个模型都按分镜落地；4.5 Preview 细节和光线变化更好，4.0 大动作、环绕运镜和速度更强。<br>
<sub>Same image, same prompt, 1080p, no retries. Both models hit the shot breakdown; 4.5 Preview wins on detail and lighting changes, 4.0 on big motion, camera orbits and speed.</sub><br>
<a href="https://note.com/akiyoshisanbass">@秋吉雅史</a>
<br><a href="https://note.com/akiyoshisanbass/n/nc1e3b8ca2f47">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="web-kling-4-5-preview-a-45-second-test-with-sound-flixly"></a>
<a href="https://www.flixly.ai/blog/kling-4-5-45-second-ai-video"><img src="https://quaint-okapi-881.convex.cloud/api/storage/64ff4969-217c-4379-ad61-4ccd850b71fc" width="240" alt="可灵 4.5 Preview：45 秒带声音实测（Flixly）"></a><br>
<b><a href="https://www.flixly.ai/blog/kling-4-5-45-second-ai-video">可灵 4.5 Preview：45 秒带声音实测（Flixly）</a></b><br>
用 7 个镜头的 45 秒故事做测试，对比 480p 草稿和 1080p 成片，附完整提示词和成败分析。<br>
<sub>A seven-shot, 45-second story test comparing a 480p draft with its 1080p render, with the full prompt and what worked and what didn't.</sub><br>
<a href="https://www.flixly.ai">@Flixly</a>
<br><a href="https://www.flixly.ai/blog/kling-4-5-45-second-ai-video">原帖</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="web-kling-4-5-what-the-first-30-clips-show"></a>
<a href="https://genativity.com/studies/kling-4-5-preview-first-30-clips"><img src="https://genativity.com/assets/articles/kling-4-5-45-second-takes.png" width="240" alt="可灵 4.5：前 30 个片段说明了什么"></a><br>
<b><a href="https://genativity.com/studies/kling-4-5-preview-first-30-clips">可灵 4.5：前 30 个片段说明了什么</a></b><br>
分析 12 月 11 日到 13 日 X 上的 30 个片段：人脸和场景能稳住 45 秒，时钟和小字仍会出错；文章也标出了哪些帖子是付费或创作者计划的。<br>
<sub>A study of 30 clips posted on X from 11 to 13 December: faces and places hold for 45 seconds, while clocks and small text still slip. Notes which posts were paid or part of a crea…</sub><br>
<a href="https://genativity.com">@Genativity</a>
<br><a href="https://genativity.com/studies/kling-4-5-preview-first-30-clips">原帖</a> · 2026-12-14
</td>
</tr>
</table>

[全部 11 条](works/reviews-comparisons.zh-CN.md)

<a id="tools-platforms"></a>

## API、平台与工具

能调用可灵 4.5 的 API、平台、插件和工具。 这里先列 7 条，共 7 条。

<table>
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
<tr>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-goes-live-on-higgsfield-90953470"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://x.com/Kling_ai/status/2132707881090953470">可灵 4.5 Preview 上线 Higgsfield</a></b><br>
可灵官方宣布 4.5 Preview 已上线 Higgsfield，主推动漫、2D 和风格化 3D。<br>
<sub>Kling announces availability on Higgsfield, pitching anime, 2D and stylized 3D.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132707881090953470">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-goes-live-on-dzine-81810564"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://x.com/Kling_ai/status/2132836380581810564">可灵 4.5 Preview 上线 Dzine</a></b><br>
可灵官方宣布 4.5 Preview 已在 Dzine 上线。<br>
<sub>Kling's announcement that the preview model is live on Dzine.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132836380581810564">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="x-kling-4-5-preview-arrives-on-magnific-35817251"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://x.com/Kling_ai/status/2132705820135817251">可灵 4.5 Preview 上线 Magnific</a></b><br>
可灵官方宣布可以在 Magnific 里使用 4.5 Preview。<br>
<sub>Kling's announcement that the preview model is available inside Magnific.</sub><br>
<a href="https://x.com/Kling_ai">@Kling_ai</a>
<br><a href="https://x.com/Kling_ai/status/2132705820135817251">原帖</a> · 2026-12-15
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="web-kling-4-5-api-and-mcp-on-fal"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://fal.ai/kling-4.5">fal 上的可灵 4.5 API 与 MCP</a></b><br>
fal 的可灵 4.5 页面：文生视频和图生视频最长 45 秒、1080p 带音频，也能先出 480p 草稿再转 1080p。<br>
<sub>fal's Kling 4.5 page: text-to-video and image-to-video up to 45 seconds at 1080p with audio, and a 480p Draft you can finish at 1080p.</sub><br>
<a href="https://fal.ai">@fal</a>
<br><a href="https://fal.ai/kling-4.5">原帖</a> · 2026-12-14
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

[全部 7 条](works/tools-platforms.zh-CN.md)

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
