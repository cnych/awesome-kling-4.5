#!/usr/bin/env python3
"""Generate README files and per-category pages from data/works.jsonl."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from urllib.parse import urlsplit

from catalog import (  # noqa: E402
    CATEGORIES,
    DATA_PATH,
    ROOT,
    WORKS_DIR,
    entries_for_category,
    load_entries,
    readable_preview_gif,
)

TEMPLATES = ROOT / "templates"
README_EN = ROOT / "README.md"
README_ZH = ROOT / "README.zh-CN.md"
FORBIDDEN = (
    "source_list",
    "Acknowledgements",
    "## 致谢",
    "## Sources",
    "video.twimg.com",
    "\u25b6",
    "awesome-gpt-6.3-astra",
    "awesome-skydive",
    "Skydive",
)


def heading(category_id: str, lang: str) -> str:
    _anchor, english, chinese, _group = next(item for item in CATEGORIES if item[0] == category_id)
    return chinese if lang == "zh" else english


def description_for(entry: dict, lang: str) -> str:
    if lang == "zh":
        return entry.get("description_zh") or entry.get("description_en") or ""
    return entry.get("description_en") or entry.get("description_zh") or ""


def title_for(entry: dict, lang: str) -> str:
    if lang == "zh" and entry.get("title_zh"):
        return entry["title_zh"]
    return entry["title"]


COLUMNS = 3
FEATURED_CARDS = 9
PAGE_SIZE = 120
# New IP / fan works stay on category pages. Existing homepage IP is unchanged.
HOMEPAGE_HOLD_IDS = {
    "x-live-action-afro-samurai-one-take-scene-91800143",
    "x-naruto-when-the-sensei-arrived-on-time-50861418",
    "x-toad-sage-versus-turtle-hermit-anime-fight-06499705",
    "x-shinjuku-showdown-episode-one-fan-animation-33807748",
    "x-red-and-silver-hero-over-a-storm-city-09145856",
    "x-sub-zero-facing-zombies-on-a-rainy-bridge-80500045",
    "x-zatch-bell-clear-note-against-brago-92660981",
    "x-bishop-xmen-one-take-action-51384423",
    "x-hulk-vs-omniman-kling45-15201854",
    "x-jojos-baitzarre-adventure-claude-83873036",
    "x-chun-li-edition-chic-higgsfield-77315270",
    "x-demon-slayer-103min-fan-film-breakdown-33266450",
    "x-shinkai-style-aesthetic-test-86226909",
    "x-aaa-boss-fight-45s-cinematic-82471834",
    "x-gakumas-remedial-group-relay-dance-92020959",
    "x-leon-resident-evil4-versus-metal-gear3-21425479",
    "x-hulk-confronts-galactus-99004220",
    "x-death-on-hold-lifetime-to-save-mother-68014975",
    "x-zodiac-girls-welcome-new-year-39997725",
    "x-kling45-warrior-and-fiery-vortex-higgsfield-74560366",
    "x-chikai-no-yaiba-episode7-last-gate-37406008",
}
# Kept verbatim from the English README edit in 3f42e81. English homepage only.
APIPOD_BANNER_EN = (
    "> 🎬 **Interactive Gallery & Kling 4.5 API/MCP**: Explore visual prompt cards on "
    "[**APIPod Kling 4.5 Gallery**](https://www.apipod.ai/prompts/kling-4-5?utm_source=github&utm_medium=readme&utm_campaign=awesome-kling45), "
    "test [**Kling 4.5 Preview API**](https://www.apipod.ai/models/kling-4.5?utm_source=github&utm_medium=readme&utm_campaign=awesome-kling45) "
    "pay-as-you-go, or generate directly from Claude Code & Cursor via "
    "[**APIPod Remote MCP**](https://www.apipod.ai/agent?utm_source=github&utm_medium=readme&utm_campaign=awesome-kling45) "
    "(**$0.20 free starter credit**)."
)
IMAGE_SUFFIXES = (".jpg", ".jpeg", ".png", ".gif", ".webp")
MAX_DESC = 180


def html_text(value: str) -> str:
    return (
        (value or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def html_url(value: str) -> str:
    return html_text((value or "").strip())


def is_image_preview(url: str) -> bool:
    """A still image on the original site. Video files never count."""
    if not url or not url.startswith("https://"):
        return False
    parts = urlsplit(url)
    if parts.netloc.lower() == "video.twimg.com":
        return False
    path = parts.path.lower()
    if path.endswith((".mp4", ".webm", ".mov", ".m4v", ".m3u8")):
        return False
    return True


def work_url(entry: dict, lang: str) -> str:
    if lang == "zh" and entry.get("url_zh"):
        return entry["url_zh"]
    return entry.get("url") or ""


def clip(text: str, limit: int = MAX_DESC) -> str:
    cleaned = " ".join((text or "").split())
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[: limit - 1].rstrip() + "…"


def page_filename(category_id: str, lang: str, page_index: int) -> str:
    suffix = "" if page_index <= 1 else f"-{page_index}"
    if lang == "zh":
        return f"{category_id}{suffix}.zh-CN.md"
    return f"{category_id}{suffix}.md"


def chunks(items: list[dict], size: int) -> list[list[dict]]:
    if not items:
        return [[]]
    return [items[index : index + size] for index in range(0, len(items), size)]


def featured_cards(chosen: list[dict]) -> list[dict]:
    chosen = [entry for entry in chosen if entry.get("id") not in HOMEPAGE_HOLD_IDS]
    with_image = [entry for entry in chosen if is_image_preview(entry.get("preview") or "")]
    if len(with_image) >= 6:
        return with_image[:FEATURED_CARDS]
    rest = [entry for entry in chosen if entry not in with_image]
    return (with_image + rest)[:FEATURED_CARDS]


def section_blurb(category_id: str, lang: str, total: int, shown: int | None = None) -> str:
    if lang == "zh":
        blurbs = {
            "showcase": "能直接打开观看的可灵 4.5 作品。每个分类先列一批，完整列表在单独的页面。",
            "cases-action": "打斗、追逐、怪兽和战争等大动作场面。",
            "cases-animation": "动漫、2D、定格和风格化动画。",
            "cases-cinematic": "短片、对白戏、预告片和一镜到底的叙事。",
            "cases-music": "MV、唱歌和口型同步。",
            "cases-creative": "文字渲染、Logo 动画、画风保持等创意用法。",
            "official": "可灵官方的帖子、页面和文档。",
            "tutorials": "教程、工作流和上手指南。",
            "prompts": "作者公开了提示词原文的作品。点开「提示词」可看全文。",
            "limits": "目前能看到的局限、瑕疵和使用限制。",
            "reviews-comparisons": "评测、竞技场榜单，以及和其他视频模型的对比。",
            "tools-platforms": "能调用可灵 4.5 的 API、平台、插件和工具。",
            "community": "新闻报道和社区讨论。",
        }
        shown_count = total if shown is None else shown
        featured = f"这里先列 {shown_count} 条，共 {total} 条。"
    else:
        blurbs = {
            "showcase": "Kling 4.5 works you can open and watch. Each shelf shows a short list and links to the full page.",
            "cases-action": "Fights, chases, monsters and battle-scale action.",
            "cases-animation": "Anime, 2D, stop-motion and stylized animation.",
            "cases-cinematic": "Short films, dialogue scenes, trailers and one-take storytelling.",
            "cases-music": "Music videos, singing and lip sync.",
            "cases-creative": "Text rendering, logo animation, style transfer and other creative uses.",
            "official": "Posts, pages and docs from Kling AI.",
            "tutorials": "Tutorials, workflows and how-to guides.",
            "prompts": "Works whose authors published the full prompt. Open \"Prompt\" to read it.",
            "limits": "Known limits, artifacts and access restrictions.",
            "reviews-comparisons": "Reviews, arena leaderboards and comparisons with other video models.",
            "tools-platforms": "APIs, platforms, plugins and tools that run Kling 4.5.",
            "community": "News coverage and community discussion.",
        }
        shown_count = total if shown is None else shown
        featured = f"Showing {shown_count} of {total}."
    text = blurbs.get(category_id, "")
    if category_id == "showcase" or shown is None:
        return text
    return f"{text} {featured}".strip()


def card_image(entry: dict, preview: str, show_gif: bool) -> str:
    if show_gif:
        gif = readable_preview_gif(entry)
        if gif:
            return gif
    if is_image_preview(preview):
        return preview
    return ""


def render_card(entry: dict, lang: str, *, show_gif: bool = False) -> str:
    title = clip(title_for(entry, lang) or entry.get("title") or "Untitled", 120)
    primary = clip(description_for(entry, lang))
    other_raw = entry.get("description_en") if lang == "zh" else entry.get("description_zh")
    other = clip(other_raw or "")
    if other == primary:
        other = ""
    url = work_url(entry, lang)
    handle = (entry.get("author_handle") or "unknown").lstrip("@")
    author_url = entry.get("author_url") or ""
    preview = entry.get("preview") or ""
    image = card_image(entry, preview, show_gif)
    parts = [f'<a id="{html_text(entry["id"])}"></a>']
    if image:
        parts.append(
            f'<a href="{html_url(url)}"><img src="{html_url(image)}" width="240" alt="{html_text(title)}"></a><br>'
        )
    else:
        missing = "无静帧预览" if lang == "zh" else "No still preview"
        parts.append(f"<p><em>{missing}</em></p>")
    parts.append(f'<b><a href="{html_url(url)}">{html_text(title)}</a></b><br>')
    if primary:
        parts.append(f"{html_text(primary)}<br>")
    if other:
        parts.append(f"<sub>{html_text(other)}</sub><br>")
    if author_url:
        parts.append(f'<a href="{html_url(author_url)}">@{html_text(handle)}</a>')
    else:
        parts.append(f"@{html_text(handle)}")
    links: list[str] = []
    post = "原帖" if lang == "zh" else "Post"
    links.append(f'<a href="{html_url(url)}">{post}</a>')
    if entry.get("demo_url"):
        demo = "演示" if lang == "zh" else "Demo"
        links.append(f'<a href="{html_url(entry["demo_url"])}">{demo}</a>')
    if entry.get("date"):
        links.append(html_text(entry["date"]))
    parts.append("<br>" + " · ".join(links))
    prompt = (entry.get("prompt") or "").strip().replace("</details>", "")
    if prompt and show_gif:
        # README shelves stay light: point to the prompts page instead of the full text.
        label = "提示词全文" if lang == "zh" else "Full prompt"
        page = "works/prompts.zh-CN.md" if lang == "zh" else "works/prompts.md"
        parts.append(f'<br><a href="{page}#{html_text(entry["id"])}">{label}</a>')
    elif prompt:
        label = "提示词" if lang == "zh" else "Prompt"
        parts.append(
            f"<details><summary>{label}</summary><p>{html_text(prompt).replace(chr(10), "<br>")}</p></details>"
        )
    return "\n".join(parts)


def render_table(entries: list[dict], lang: str, *, show_gif: bool = False) -> str:
    if not entries:
        return "_Add yours._" if lang == "en" else "_等你来加。_"
    rows: list[str] = ["<table>"]
    for start in range(0, len(entries), COLUMNS):
        rows.append("<tr>")
        group = entries[start : start + COLUMNS]
        for entry in group:
            rows.append(
                f'<td width="33%" valign="top">\n{render_card(entry, lang, show_gif=show_gif)}\n</td>'
            )
        for _empty in range(COLUMNS - len(group)):
            rows.append('<td width="33%" valign="top"></td>')
        rows.append("</tr>")
    rows.append("</table>")
    return "\n".join(rows)


def render_category_block(entries: list[dict], category_id: str, lang: str) -> str:
    chosen = entries_for_category(entries, category_id)
    featured = featured_cards(chosen)
    title = heading(category_id, lang)
    topic = not category_id.startswith("cases-")
    lines = [
        f'<a id="{category_id}"></a>',
        "",
        f"## {title}" if topic else f"### {title}",
        "",
        section_blurb(category_id, lang, len(chosen), shown=len(featured)),
        "",
        render_table(featured, lang, show_gif=True),
        "",
    ]
    full = f"works/{page_filename(category_id, lang, 1)}"
    if lang == "zh":
        lines.append(f"[全部 {len(chosen)} 条]({full})")
    else:
        lines.append(f"[All {len(chosen)}]({full})")
    return "\n".join(lines).rstrip()


def render_toc(lang: str, entries: list[dict] | None = None) -> str:
    lines = ["<a id=\"contents\"></a>", "", "## 目录" if lang == "zh" else "## Contents", ""]
    what = "可灵 4.5 是什么" if lang == "zh" else "What is Kling 4.5"
    entry = "条目格式" if lang == "zh" else "Entry format"
    lines.append(f"- [{what}](#what-is-kling-4-5)")
    lines.append(f"- [{entry}](#entry-format)")
    show = "热门案例" if lang == "zh" else "Featured cases"
    lines.append(f"- [{show}](#showcase)")
    for category_id, english, chinese, group in CATEGORIES:
        if group != "showcase":
            continue
        if entries is not None and not entries_for_category(entries, category_id):
            continue
        label = chinese if lang == "zh" else english
        lines.append(f"  - [{label}](#{category_id})")
    for category_id, english, chinese, group in CATEGORIES:
        if group == "showcase":
            continue
        if entries is not None and not entries_for_category(entries, category_id):
            continue
        label = chinese if lang == "zh" else english
        lines.append(f"- [{label}](#{category_id})")
    how = "如何调用" if lang == "zh" else "How to call it"
    lines.append(f"- [{how}](#how-to-call)")
    contributing = "贡献" if lang == "zh" else "Contributing"
    license_label = "许可证" if lang == "zh" else "License"
    lines.append(f"- [{contributing}](#contributing)")
    lines.append(f"- [{license_label}](#license)")
    return "\n".join(lines)


def render_showcase(entries: list[dict], lang: str) -> str:
    title = "热门案例" if lang == "zh" else "Featured cases"
    parts = [
        "<a id=\"showcase\"></a>",
        "",
        f"## {title}",
        "",
        section_blurb("showcase", lang, 0),
        "",
    ]
    for category_id, _english, _chinese, group in CATEGORIES:
        if group != "showcase":
            continue
        if not entries_for_category(entries, category_id):
            continue
        parts.append(render_category_block(entries, category_id, lang))
        parts.append("")
    return "\n".join(parts).rstrip()


def render_topics(entries: list[dict], lang: str) -> str:
    parts = []
    for category_id, _english, _chinese, group in CATEGORIES:
        if group == "showcase":
            continue
        if not entries_for_category(entries, category_id):
            continue
        parts.append(render_category_block(entries, category_id, lang))
        parts.append("")
    return "\n".join(parts).rstrip()


def header(lang: str) -> str:
    badges = [
        "[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)",
        "[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)]("
        + ("CONTRIBUTING.zh-CN.md" if lang == "zh" else "CONTRIBUTING.md")
        + ")",
        "[![Last commit](https://img.shields.io/github/last-commit/cnych/awesome-kling-4.5)](https://github.com/cnych/awesome-kling-4.5/commits/main)",
    ]
    if lang == "zh":
        return "\n".join(
            ["# Awesome Kling 4.5", "", *badges, "",
             "精选可灵 Kling 4.5（Kling 4.5 Preview）的作品、提示词、教程、评测和工具，中英双语同步维护。每条都链到原帖并署名原作者。",
             "", "[English](README.md) · **简体中文**"]
        )
    return "\n".join(
        ["# Awesome Kling 4.5", "", *badges, "",
         "A curated bilingual list of Kling 4.5 (Kling 4.5 Preview) works, prompts, tutorials, reviews and tools. Every entry links to the original post and credits its author.",
         "", "**English** · [简体中文](README.zh-CN.md)"]
    )


def render_readme(entries: list[dict], lang: str) -> str:
    body_name = "body.zh-CN.md" if lang == "zh" else "body.en.md"
    back_name = "back.zh-CN.md" if lang == "zh" else "back.en.md"
    body = (TEMPLATES / body_name).read_text(encoding="utf-8").strip()
    back = (TEMPLATES / back_name).read_text(encoding="utf-8").strip()
    parts = [
        header(lang),
        "",
        *([APIPOD_BANNER_EN, ""] if lang == "en" else []),
        render_toc(lang, entries),
        "",
        body,
        "",
        render_showcase(entries, lang),
        "",
        render_topics(entries, lang),
        "",
        back,
        "",
    ]
    return "\n".join(parts)


def pager(category_id: str, lang: str, page_index: int, page_count: int) -> str:
    if page_count <= 1:
        return ""
    other = "en" if lang == "zh" else "zh"
    bits: list[str] = []
    if page_index > 1:
        label = "上一页" if lang == "zh" else "Previous"
        bits.append(f"[{label}]({page_filename(category_id, lang, page_index - 1)})")
    page_label = f"{page_index} / {page_count}"
    bits.append(page_label)
    if page_index < page_count:
        label = "下一页" if lang == "zh" else "Next"
        bits.append(f"[{label}]({page_filename(category_id, lang, page_index + 1)})")
    switch = "English" if lang == "zh" else "简体中文"
    bits.append(f"[{switch}]({page_filename(category_id, other, page_index)})")
    return " · ".join(bits)


def render_category_pages(entries: list[dict], category_id: str, lang: str) -> dict[Path, str]:
    chosen = entries_for_category(entries, category_id)
    pages = chunks(chosen, PAGE_SIZE)
    title = heading(category_id, lang)
    home = "../README.zh-CN.md" if lang == "zh" else "../README.md"
    home_label = "返回清单" if lang == "zh" else "Back to the list"
    files: dict[Path, str] = {}
    for page_index, page_entries in enumerate(pages, start=1):
        nav = pager(category_id, lang, page_index, len(pages))
        count_line = (
            f"共 {len(chosen)} 条。本页 {len(page_entries)} 条。"
            if lang == "zh"
            else f"{len(chosen)} works. This page shows {len(page_entries)}."
        )
        lines = [
            f"# {title}",
            "",
            f"[{home_label}]({home})",
            "",
            section_blurb(category_id, lang, len(chosen)),
            "",
            count_line,
        ]
        if nav:
            lines.extend(["", nav])
        lines.extend(["", render_table(page_entries, lang)])
        if nav:
            lines.extend(["", nav])
        lines.append("")
        files[WORKS_DIR / page_filename(category_id, lang, page_index)] = "\n".join(lines)
    return files


def render_index(entries: list[dict], lang: str) -> str:
    title = "分类" if lang == "zh" else "Categories"
    home = "../README.zh-CN.md" if lang == "zh" else "../README.md"
    lines = [f"# {title}", "", f"[README]({home})", ""]
    for category_id, english, chinese, _group in CATEGORIES:
        chosen = entries_for_category(entries, category_id)
        if not chosen:
            continue
        label = chinese if lang == "zh" else english
        page_count = max(1, (len(chosen) + PAGE_SIZE - 1) // PAGE_SIZE) if chosen else 1
        name = page_filename(category_id, lang, 1)
        if page_count > 1:
            note = f"{len(chosen)}，{page_count} 页" if lang == "zh" else f"{len(chosen)}, {page_count} pages"
        else:
            note = str(len(chosen))
        lines.append(f"- [{label}]({name}) ({note})")
    lines.append("")
    return "\n".join(lines)


def generated_files(entries: list[dict]) -> dict[Path, str]:
    files = {
        README_EN: render_readme(entries, "en"),
        README_ZH: render_readme(entries, "zh"),
        WORKS_DIR / "README.md": render_index(entries, "en"),
        WORKS_DIR / "README.zh-CN.md": render_index(entries, "zh"),
    }
    for category_id, _english, _chinese, _group in CATEGORIES:
        if not entries_for_category(entries, category_id):
            continue
        files.update(render_category_pages(entries, category_id, "en"))
        files.update(render_category_pages(entries, category_id, "zh"))
    return files


def forbid(text: str, path: Path) -> list[str]:
    problems = []
    for token in FORBIDDEN:
        if token in text:
            problems.append(f"{path} contains {token!r}")
    return problems


def stale_work_pages(files: dict[Path, str]) -> list[Path]:
    if not WORKS_DIR.exists():
        return []
    keep = {path.resolve() for path in files if path.parent == WORKS_DIR}
    return [path for path in WORKS_DIR.glob("*.md") if path.resolve() not in keep]


def write_or_check(files: dict[Path, str], check: bool) -> int:
    problems: list[str] = []
    largest = 0
    largest_path = ""
    for path, text in files.items():
        problems.extend(forbid(text, path))
        size = len(text.encode("utf-8"))
        if size > largest:
            largest = size
            largest_path = str(path.relative_to(ROOT))
        if size > 450_000:
            problems.append(f"{path.relative_to(ROOT)} is {size} bytes, over the 450 KB page budget")
        if check:
            try:
                current = path.read_text(encoding="utf-8")
            except OSError:
                current = None
            if current != text:
                problems.append(f"out of date: {path.relative_to(ROOT)}")
    for path in stale_work_pages(files):
        problems.append(f"stale generated file: {path.relative_to(ROOT)}")
    if problems and check:
        print("\n".join(problems), file=sys.stderr)
        return 1
    if problems and not check:
        # Size and content problems are about the new text. Stale files are removed
        # only when the new pages themselves are within budget.
        real = [item for item in problems if not item.startswith("stale generated file:")]
        if real:
            print("\n".join(real), file=sys.stderr)
            return 1
    if not check:
        for path in stale_work_pages(files):
            path.unlink()
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    action = "OK" if check else "Wrote"
    print(f"{action} {len(files)} files from {DATA_PATH.relative_to(ROOT)}; largest {largest_path} {largest} bytes")
    return 0


def main() -> int:
    check = "--check" in sys.argv
    entries = load_entries()
    return write_or_check(generated_files(entries), check)


if __name__ == "__main__":
    raise SystemExit(main())
