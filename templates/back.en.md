<a id="how-to-call"></a>

## How to call it

- **Kling app:** the simplest route. Use Kling on the web or desktop, start in 480p Draft Mode, and render the take you like at 1080p.
- **Kling MCP, CLI and skills:** connect a coding agent with Kling's [agent skills](https://github.com/klingai-tech/skills).
- **Official API:** currently limited to select enterprise customers and developers. See Kling's [API video pricing](https://kling.ai/document-api/pricing/base/video.md).
- **Third-party hosts:** [fal](https://fal.ai/kling-4.5), [Replicate](https://replicate.com/kwaivgi/kling-v4.5-preview) and [ComfyUI partner nodes](https://docs.comfy.org/tutorials/partner-nodes/kling/kling-4-5-preview) also list it. Check each host's page for parameters.
- **APIPod:** [APIPod](https://www.apipod.ai/models/kling-4.5) lists Kling 4.5 Preview in beta as `kling-4.5-preview-t2v` (text-to-video) and `kling-4.5-preview-i2v` (first/last frame to video). Video jobs are async: submit, get a `task_id`, then poll for the result.

Text-to-video, 480p draft:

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

Render the draft you like at 1080p (prompt and duration are inherited from the draft):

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

Image-to-video from a first frame and an optional last frame:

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

Check the job:

```bash
curl https://api.apipod.ai/v1/videos/status/<task_id> \
  -H "Authorization: Bearer $APIPOD_API_KEY"
```

`duration` takes whole seconds from 3 to 45. `resolution` is `480p` or `1080p`. Text-to-video also takes `aspect_ratio` (16:9, 9:16, 21:9, 4:3, 1:1, 3:4 or adaptive). Image-to-video follows the first frame's aspect ratio.

<a id="contributing"></a>

## Contributing

PRs welcome. Every entry needs a live original link and author credit, and must be clearly made with or about Kling 4.5 / Kling 4.5 Preview. No NSFW, no pure reposts, no older-version work presented as 4.5. Full rules: [CONTRIBUTING.md](CONTRIBUTING.md).

<a id="license"></a>

## License

[CC0 1.0](LICENSE). The catalog text is dedicated to the public domain. Linked works remain the property of their authors.
