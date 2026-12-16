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
