---
slug: "xt-youtube"
name: xt-youtube
display_name: YouTube数据助手
display_name_en: YouTube Data Assistant
description: "YouTube（油管） 视频搜索与频道内容分析。用户要搜索某主题/关键词/教程/评测视频、找长视频或 Shorts 参考、查看视频详情与公开指标、采集评论和回复、整理频道作品、提取可用字幕或基于字幕总结视频时使用；收到 youtube.com／youtu.be 视频链接、videoId、channelId 要查真实数据时也应调用（YouTube / 油管 / Shorts / 视频字幕 / 频道对标 / 观众需求 / 竞品研究）。仅处理公开数据与可用字幕，不支持频道后台、收益广告数据、订阅者名单及上传发布。"
description_zh: "YouTube（油管） 视频搜索与频道内容分析。用户要搜索某主题/关键词/教程/评测视频、找长视频或 Shorts 参考、查看视频详情与公开指标、采集评论和回复、整理频道作品、提取可用字幕或基于字幕总结视频时使用；收到 youtube.com／youtu.be 视频链接、videoId、channelId 要查真实数据时也应调用（YouTube / 油管 / Shorts / 视频字幕 / 频道对标 / 观众需求 / 竞品研究）。仅处理公开数据与可用字幕，不支持频道后台、收益广告数据、订阅者名单及上传发布。"
description_en: "Search public YouTube videos and analyze channel posts and captions. Use for topic, tutorial or review videos, channel Videos/Shorts, video details and public metrics, comments and replies, available captions, caption-based summaries, audience needs and channel comparisons. Trigger on youtube.com or youtu.be video URLs or video/channel identifiers supplied for real video data, captions, comments or channel posts. Public video data and available captions only. Excludes creator dashboards, revenue/ad data, subscriber lists and uploading or publishing."
examples_zh:
- 找 YouTube 上关于 AI meeting assistant 的评测视频，整理主要对比维度和公开指标。
- 提取这个 YouTube 视频的可用字幕，基于字幕总结核心观点并注明依据。
- 整理这个频道的 Videos 和 Shorts 样本，分析它最近的内容方向。
- 分析这条视频的实际评论与回复，提炼观众疑问和下一期选题。
examples_en:
- Retrieve the available captions for this YouTube video and summarize the main arguments.
- Compare a competitor channel's Videos and Shorts and summarize audience questions from relevant comments.
version: 1.0.0
author: 小题
---

# YouTube数据助手

围绕 YouTube（油管）主题搜索、视频链接和频道标识，查询视频详情、公开指标、评论及回复、Videos／Shorts 与可用字幕，用于视频摘要、教程与评测整理、竞品频道对标、观众需求洞察和内容选题。

## 连接与鉴权

首先读 [鉴权入口](references/auth-prompt.md)。安装、更新、查看文档不发起授权。已有可用连接直接处理任务，不额外采集探测连接；工具存在但能力缺失时说明缺失，不重新授权。

- 连接名 ai-tool-center，兼容宿主命名空间 ai_tool_center；服务地址 https://middle-aitool.gbotai.cn/mcp。
- 本包业务入口是 collect_overseas，不是 collect_domestic。按宿主真实工具名调用，command 选择子命令，request 传精确参数；不使用 Shell／临时 HTTP 直连模拟已提供的 MCP 工具。
- WorkBuddy 使用小题服务端返回的链接／二维码授权；Python 3.11+ 脚本只处理授权状态与暂存信息，由宿主原生文件工具最小合并客户端配置。其他支持远程 MCP 的宿主按鉴权入口使用用户主动提供的小题 Key。
- 没有可用连接时仅完成对应引导并等待用户后续回复；已有配置但工具未加载时读 [客户端加载](references/client-loading.md)。
- Key 仅用于客户端连接认证，不填入业务参数，不在本包、日志或回复保存／回显；不请求用户的平台登录 Cookie。

## 能力

| 目标 | 子命令 |
| --- | --- |
| 关键词搜索 | search_social_posts，platform=youtube |
| 视频详情 | get_social_post_detail，platform=youtube |
| 评论／回复 | get_social_post_comments／get_social_comment_replies，platform=youtube |
| 频道 Videos／Shorts | get_youtube_channel_videos／get_youtube_channel_shorts |
| 字幕语言／字幕查询入口 | get_youtube_video_captions |

YouTube 回复依赖父评论真实返回的回复 cursor，不能用 commentId 替代；Videos 与 Shorts 的续查键分别是 cursor 与 continuationToken。字幕格式仅 srt／xml／json3／txt。 字幕首查可能只有语言目录，正文与语言列表必须区分；楼中楼也只能在实际调用成功后称为已获取。

本包不发布、删除、点赞、关注或私信，不读取私有内容、不绕过访问限制。媒体地址不保证无水印、最高画质或长期可用。定时监控、文件／表格导出、翻译和完整视听拆解需要宿主另有能力及对应任务，不能仅凭这些数据命令宣称完成。

## 额度不足

小题 MCP 明确返回余额不足、额度不足、可用额度耗尽、insufficient_balance、insufficient_quota 或对应的 402 提示时，无论提示位于 MCP isError、业务 code／msg／message 或 HTTP 响应中，都停止新增调用，保留已经取得的结果与未完成任务进度，并向用户完整发送：

> 小题AI工具额度不足，请前往 [小题官网](https://xt.gbotai.cn/) 充值。充值完成后回复「已充值」，我会继续刚才的任务。

充值提示必须带上方可点击的官网链接，不能只说“额度不足”或“去官网查看”。不把额度不足当作鉴权失败，不引导重新授权或反复重试；用户回复“已充值”后复用现有连接，在原任务范围内从必要断点继续。其他限流、权限或网络错误按其真实原因处理，不能一律提示充值。

## 执行

1. 采用用户已经提供的真实关键词、作品／账号标识或链接、数量和范围。缺少必要信息再询问；默认一个结果页，不自动全量采集。
2. 已连接后读 [任务链路](references/recipes.md)，选择最短查询。调用前阅读 [命令说明](references/mcp-tools.md) 的对应条目，不搬用其他平台参数。
3. platform 仅在通用命令要求时按本平台填写；独立命令不增加未声明字段。只将用户提供或真实返回的 ID、链接和分页上下文接到下一步，不猜标识、签名或返回层级。
4. 直接解析本次响应，检查 MCP isError 和业务 success=true、code=200，并核对原始平台状态。已有数据够用就整理，缺字段才补详情或资料；不要为每条结果机械重复查询。
5. 只按支持的字段分页并去重，达到范围、无更多、无有效游标、无新增或上下文重复即停；评论与回复使用各自上下文。
6. 先给结论，再给真实样本与来源，标注查询北京时间、筛选范围和样本量。缺字段不补0，不将公开粉丝／订阅计数写成名单或后台画像，不把简介／字幕冒充完整视听分析。详见 [输出与异常](references/output-and-errors.md)。

## 使用示例

- 找 YouTube 上关于 AI meeting assistant 的评测视频，整理主要对比维度和公开指标。
- 提取这个 YouTube 视频的可用字幕，基于字幕总结核心观点并注明依据。
- 整理这个频道的 Videos 和 Shorts 样本，分析它最近的内容方向。
- 分析这条视频的实际评论与回复，提炼观众疑问和下一期选题。

## 包内资源

- [鉴权入口](references/auth-prompt.md)：本包唯一鉴权与凭据处理入口。
- [客户端加载](references/client-loading.md)：配置存在但工具未加载时排查。
- [命令说明](references/mcp-tools.md)：精确参数、枚举、返回结构和分页限制。
- [任务链路](references/recipes.md)：按目标选择最短调用。
- [输出与异常](references/output-and-errors.md)：完整性核验、停止条件与失败处理。
- [接入说明](references/backend-requirements.md)：授权协议与原生写入校验。
- scripts/connect_mcp.py：仅用于授权，不执行数据查询。
