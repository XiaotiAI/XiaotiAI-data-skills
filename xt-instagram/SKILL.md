---
slug: "xt-instagram"
name: xt-instagram
display_name: Instagram数据助手
display_name_en: Instagram Data Assistant
description: "Instagram（IG／INS） 公开数据搜索与账号分析。用户要搜索某行业/关键词的帖子、找 Hashtag 话题内容、找 Reels 短视频或爆款参考、分析博主/网红/竞品账号（简介、粉丝数、主页作品）、查看帖子文案与图片/视频及互动数据时使用；收到 instagram.com 帖子或主页链接、shortcode、公开用户名要查真实数据时也应调用（IG / INS / IG Reels / 达人对标 / 种草调研 / 竞品研究）。仅处理公开数据，不支持 Stories、私信、发布及广告。"
description_zh: "Instagram（IG／INS） 公开数据搜索与账号分析。用户要搜索某行业/关键词的帖子、找 Hashtag 话题内容、找 Reels 短视频或爆款参考、分析博主/网红/竞品账号（简介、粉丝数、主页作品）、查看帖子文案与图片/视频及互动数据时使用；收到 instagram.com 帖子或主页链接、shortcode、公开用户名要查真实数据时也应调用（IG / INS / IG Reels / 达人对标 / 种草调研 / 竞品研究）。仅处理公开数据，不支持 Stories、私信、发布及广告。"
description_en: "Search public Instagram (IG/INS) content and analyze accounts. Use for keyword or hashtag posts, Reels and viral references, creator or competitor profiles, follower counts, profile posts, post content, engagement and comment feedback. Trigger on instagram.com post, Reel or profile URLs, shortcodes or public usernames supplied for real-data queries, creator comparisons, seeding research or competitor analysis. Public data only. Excludes Stories, follower lists, messaging, publishing and ad dashboards."
examples_zh:
- 在 Instagram 上找适合护肤品牌参考的 Reels，整理内容主题、作者和互动表现。
- '搜索 #singaporetravel 的公开帖子，看看常见拍摄主题和文案角度。'
- 分析这个 Instagram 博主的公开简介、粉丝数和主页作品，归纳内容定位。
- 读取这条 Instagram 帖子的文案与媒体信息，结合实际可用的评论分析用户反馈。
examples_en:
- Find Instagram Reels about skincare and compare their themes and public engagement.
- Analyze the public profile and posts of this Instagram competitor using the supplied username.
version: 1.0.0
author: 小题
---

# Instagram数据助手

围绕 Instagram（INS／IG）关键词、Hashtag、Reels、帖子链接与公开主页，获取内容、媒体信息、互动数据、账号资料及作品，为海外种草、达人对标、竞品研究和选题提供依据；评论与楼中楼按实际接口可用性处理。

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
| 关键词／Hashtag／Reels 搜索 | search_instagram_general／search_instagram_hashtag_posts／search_instagram_reels |
| 作品详情 | get_social_post_detail，platform=instagram |
| 评论／楼中楼 | get_social_post_comments／get_social_comment_replies，platform=instagram |
| 公开账号资料／粉丝数 | get_social_user_profile，platform=instagram |
| 主页作品 | get_social_user_posts，platform=instagram |

详情与一级评论用 code，回复用 mediaId 加 commentId；数字作品 ID 不能取 caption.id 或 user.id。粉丝数不等于粉丝名单。 评论接口若返回解析失败就停止该分支，不宣称取得评论；回复查询须先有真实父评论。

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

- 在 Instagram 上找适合护肤品牌参考的 Reels，整理内容主题、作者和互动表现。
- 搜索 #singaporetravel 的公开帖子，看看常见拍摄主题和文案角度。
- 分析这个 Instagram 博主的公开简介、粉丝数和主页作品，归纳内容定位。
- 读取这条 Instagram 帖子的文案与媒体信息，结合实际可用的评论分析用户反馈。

## 包内资源

- [鉴权入口](references/auth-prompt.md)：本包唯一鉴权与凭据处理入口。
- [客户端加载](references/client-loading.md)：配置存在但工具未加载时排查。
- [命令说明](references/mcp-tools.md)：精确参数、枚举、返回结构和分页限制。
- [任务链路](references/recipes.md)：按目标选择最短调用。
- [输出与异常](references/output-and-errors.md)：完整性核验、停止条件与失败处理。
- [接入说明](references/backend-requirements.md)：授权协议与原生写入校验。
- scripts/connect_mcp.py：仅用于授权，不执行数据查询。
