---
slug: "xt-tiktok"
name: xt-tiktok
display_name: TikTok数据助手
display_name_en: TikTok Data Assistant
description: "TikTok 海外短视频搜索与达人账号分析。用户要搜索某行业/关键词/产品相关视频、找爆款参考、查看作品文案与媒体及互动数据、采集评论和楼中楼、分析达人/品牌/竞品账号（简介、粉丝数、主页作品）时使用；收到 tiktok.com 作品或主页链接、作品 ID、公开用户名要查真实数据时也应调用（TikTok / 海外短视频 / 评论洞察 / 达人对标 / 跨境调研 / 竞品研究）。仅处理公开数据，不支持国内抖音、粉丝名单、TikTok Shop、直播、私信、发布及广告。"
description_zh: "TikTok 海外短视频搜索与达人账号分析。用户要搜索某行业/关键词/产品相关视频、找爆款参考、查看作品文案与媒体及互动数据、采集评论和楼中楼、分析达人/品牌/竞品账号（简介、粉丝数、主页作品）时使用；收到 tiktok.com 作品或主页链接、作品 ID、公开用户名要查真实数据时也应调用（TikTok / 海外短视频 / 评论洞察 / 达人对标 / 跨境调研 / 竞品研究）。仅处理公开数据，不支持国内抖音、粉丝名单、TikTok Shop、直播、私信、发布及广告。"
description_en: "Search public TikTok videos, collect comments and analyze creator accounts. Use for industry, product or location videos, viral references, video content and engagement, comments and replies, creator profiles and posts, cross-border content research and competitor comparisons. Trigger on tiktok.com video or profile URLs, public usernames or real post/account identifiers supplied for data retrieval, content analysis or audience feedback. Public data only. Excludes mainland Douyin, follower lists, TikTok Shop, live streams, messaging, publishing and ad dashboards."
examples_zh:
- 找 TikTok 上关于 portable blender 的热门内容样本，整理卖点、文案和互动表现。
- 分析这条 TikTok 视频及实际评论，归纳用户疑问、反对意见和购买需求线索。
- 看看这个 TikTok 达人的公开资料和主页作品，判断其内容主题是否适合品牌参考。
- 搜索 Singapore travel 相关 TikTok 视频，对比不同作者的选题角度。
examples_en:
- Find TikTok videos about portable blenders and compare their messaging and public engagement.
- Collect comments and replies for this TikTok video and summarize recurring customer questions.
version: 1.0.0
author: 小题
---

# TikTok数据助手

从 TikTok 关键词、作品链接、达人用户名或主页标识发起查询，获取作品详情、互动指标、评论及回复、账号资料和主页作品，用于海外爆款研究、跨境内容选题、竞品与达人对标、产品反馈和评论需求洞察。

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
| 关键词搜索作品 | search_tiktok_posts |
| 作品详情 | get_tiktok_post_detail |
| 评论／楼中楼 | get_social_post_comments／get_social_comment_replies，platform=tiktok |
| 账号公开资料／粉丝数 | get_social_user_profile，platform=tiktok |
| 主页作品 | get_social_user_posts，platform=tiktok |

详情 postId 与评论 awemeId 不同；主页作品必须使用真实 secUid。粉丝能力仅指公开计数，不含粉丝名单。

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

- 找 TikTok 上关于 portable blender 的热门内容样本，整理卖点、文案和互动表现。
- 分析这条 TikTok 视频及实际评论，归纳用户疑问、反对意见和购买需求线索。
- 看看这个 TikTok 达人的公开资料和主页作品，判断其内容主题是否适合品牌参考。
- 搜索 Singapore travel 相关 TikTok 视频，对比不同作者的选题角度。

## 包内资源

- [鉴权入口](references/auth-prompt.md)：本包唯一鉴权与凭据处理入口。
- [客户端加载](references/client-loading.md)：配置存在但工具未加载时排查。
- [命令说明](references/mcp-tools.md)：精确参数、枚举、返回结构和分页限制。
- [任务链路](references/recipes.md)：按目标选择最短调用。
- [输出与异常](references/output-and-errors.md)：完整性核验、停止条件与失败处理。
- [接入说明](references/backend-requirements.md)：授权协议与原生写入校验。
- scripts/connect_mcp.py：仅用于授权，不执行数据查询。
