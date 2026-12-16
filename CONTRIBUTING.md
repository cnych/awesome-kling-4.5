# Contributing

Thanks for helping keep **awesome-kling-4.5** accurate.

[简体中文](CONTRIBUTING.zh-CN.md)

## What we list

Works, tutorials, prompts, reviews, comparisons and tools that are clearly made with or about **Kling 4.5 / Kling 4.5 Preview**.

## What we reject

- NSFW, hateful, or otherwise policy-violating content
- Kling 4.0 or other versions presented as 4.5
- Pure reposts or quote posts that add nothing
- Copies of someone else's post under a new account (credit the original author instead)
- Links to video.twimg.com or play-badge markers on cards (GitHub visitors get Unauthorized)
- Links to, or credits for, other awesome lists or aggregations in the README

## How to add an entry

Edit `data/works.jsonl` (one JSON object per line), or run:

    scripts/add-entry --title "..." --url "https://x.com/<user>/status/<id>" --author "<user>" \
      --author-url "https://x.com/<user>" --category cases-action \
      --description-en "..." --description-zh "..." --date 2026-12-16

Then rebuild the pages:

    python3 scripts/build_readme.py

README.md, README.zh-CN.md and everything in works/ are generated. Don't edit them by hand; CI runs `python3 scripts/build_readme.py --check`.

## Fields

Required: id, title, url, author_handle, author_url, category, description_en, date (YYYY-MM-DD), kind.

Recommended: title_zh and description_zh written in real Chinese (not a copy of the English, not the first line of the post).

Optional: url_zh, prompt (only the author's published prompt text, verbatim), preview (an https still image from the original link, such as pbs.twimg.com), demo_url, likes.

Categories: official, tutorials, prompts, cases-action, cases-animation, cases-cinematic, cases-music, cases-creative, limits, reviews-comparisons, tools-platforms, community. The Prompts page lists every entry that carries a prompt.

## Verification

Open the original URL yourself. For X, use https://x.com/<user>/status/<id>. Credit the original author. Don't invent numbers, quotes or links.

## License

By contributing, you agree the catalog text is CC0. Linked works stay with their authors.
