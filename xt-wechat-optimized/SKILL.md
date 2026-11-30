---
slug: "xt-wechat-optimized"
name: xt-wechat
display_name: 微信数据助手
display_name_en: WeChat Data Assistant
description: "微信（微信公众号／视频号）公开数据查询与分析。用户要查询已知公众号资料与文章列表、提取文章正文与配图、查询公开互动指标（阅读、点赞、在看）、读取文章留言与回复、按关键词搜索视频号内容、获取已知视频号账号的公开作品时使用；收到 mp.weixin.qq.com 文章链接、公众号标识或真实视频号账号标识要查真实数据时也应调用；适用于公众号选题、文章拆解、账号内容对标、品牌内容研究与评论需求洞察。不提供公众号全网关键词搜索、微信聊天、朋友圈、通讯录、私信发布、粉丝名单、视频号直播与商品及创作者后台数据。"
description_zh: "微信（微信公众号／视频号）公开数据查询与分析。用户要查询已知公众号资料与文章列表、提取文章正文与配图、查询公开互动指标（阅读、点赞、在看）、读取文章留言与回复、按关键词搜索视频号内容、获取已知视频号账号的公开作品时使用；收到 mp.weixin.qq.com 文章链接、公众号标识或真实视频号账号标识要查真实数据时也应调用；适用于公众号选题、文章拆解、账号内容对标、品牌内容研究与评论需求洞察。不提供公众号全网关键词搜索、微信聊天、朋友圈、通讯录、私信发布、粉丝名单、视频号直播与商品及创作者后台数据。"
description_en: "Query and analyze public WeChat Official Account and Channels data. Use for known Official Account profiles and articles, article text/images and public metrics (reads, likes and watching), article comments and replies, keyword Channels searches and public videos from known Channels accounts; also trigger on mp.weixin.qq.com article URLs, Official Account identifiers or real Channels account identifiers supplied for data queries. Supports article topic planning and analysis, account comparisons, brand content research and comment demand insights. Excludes global Official Account keyword search, chats, Moments, contacts, messaging/publishing, follower lists, Channels live commerce and creator dashboards."
examples_zh:
  - 搜索视频号上关于厦门旅游的内容，整理标题、作者和实际返回的互动信息。
  - 分析这篇公众号文章的正文、配图信息和互动数据。
  - 根据这个公众号标识或文章链接，整理它的近期文章与选题。
examples_en:
  - Query public WeChat content through Xiaoti MCP and summarize the actual returned data.
version: 1.0.0
author: 小题
---

# 微信数据助手

查询公众号资料、文章列表、正文与互动指标，分析公开评论，并搜索视频号内容，为内容调研与账号对标提供真实数据依据。

## 连接与鉴权

首先读取 [鉴权入口](references/auth-prompt.md)。安装、更新、查看文档不发起授权。已有可用小题工具直接执行业务，不为探测连接额外采集；只问配置时按对应引导说明。

- 依赖连接 `ai-tool-center`，兼容宿主命名空间 `ai_tool_center`；服务地址 `https://middle-aitool.gbotai.cn/mcp`。
- 业务工具是 `collect_domestic`，把下表的子命令放进 command，参数放进 request；使用宿主真实提供的工具，不改成 Shell／临时 HTTP 直连。
- WorkBuddy 使用小题服务端返回的链接／二维码授权；Python 3.11+ 辅助脚本仅处理授权状态与暂存数据，由宿主原生文件工具最小合并客户端配置。其他支持远程 MCP 的宿主按鉴权入口使用用户主动提供的小题 Key。
- 工具不可用时本轮只完成连接引导，等待用户后续回复；已配置但工具未加载时读 [客户端加载](references/client-loading.md)。能力缺失不等于鉴权失败，不重复创建连接。
- Key 仅用于客户端连接认证，不作为业务 token、cookies、session_id 或查询参数，不写进本包、日志与回复。

## 能力

| 用户目标 | 小题 MCP 子命令 |
| --- | --- |
| 公众号资料／文章列表 | get_wechat_mp_account_profile／get_wechat_mp_account_articles |
| 文章正文／互动指标 | get_wechat_mp_article_detail／get_wechat_mp_article_stats |
| 公开留言／已知父评论的回复 | get_wechat_mp_article_comments／get_wechat_mp_comment_replies |
| 视频号关键词搜索 | search_channels_videos |
| 已知真实视频号 username 的作品 | get_channels_user_videos（条件入口） |

不提供公众号全网关键词搜索、微信聊天／朋友圈／通讯录、粉丝名单、私信发布、后台用户画像、视频号独立详情／评论／直播／商品。视频号内部 username 不等于昵称或公众号标识，搜索结果缺失时不能猜测接力。

不发布、删除、点赞、关注或私信，不请求平台登录 Cookie、不读取私人数据或绕过访问限制。持续监测、文件生成、外部表格写入、视频视听分析需宿主另有能力，不能仅凭本包查询命令声称完成。

## 公众号入口选择

常规先用 get_wechat_mp_* 主命令；可恢复业务失败或任务关键字段缺失时，按 [命令说明](references/mcp-tools.md)「公众号备用策略」自动切换同功能 get_wechat_* 一次。每个逻辑请求主／备用各至多一次，不与普通重试叠加；额度不足、鉴权失效、访问限制、限流与参数错误先按各自规则处理，不靠备用命令绕过。

仅需要极简文章内容／轻量评论时，可以直接选 get_mp_article_detail／get_mp_article_comments，参数为驼峰 articleUrl；它们不是两组命令都失败后的默认第三层重试。正常空列表不当作故障，数字 0 不当作缺失。备用请求按参数白名单构造，分页状态不跨命令族盲目迁移。

## 额度不足

小题 MCP 明确返回余额不足、额度不足、可用额度耗尽、insufficient_balance、insufficient_quota 或对应的 402 提示时，无论提示位于 MCP isError、业务 code／msg／message 或 HTTP 响应中，都停止新增调用，保留已经取得的结果与未完成任务进度，并向用户完整发送：

> 小题AI工具额度不足，请前往 [小题官网](https://xt.gbotai.cn/) 充值。充值完成后回复「已充值」，我会继续刚才的任务。

充值提示必须带上方可点击的官网链接，不能只说“额度不足”或“去官网查看”。不把额度不足当作鉴权失败，不引导重新授权或反复重试；用户回复“已充值”后复用现有连接，在原任务范围内从必要断点继续。其他限流、权限或网络错误按其真实原因处理，不能一律提示充值。

## 执行

1. 采用用户已提供的真实关键词、标识／链接、数量和范围，缺少必要输入时再询问。默认一个结果页，不自动全量采集。
2. 连接可用后读 [任务链路](references/recipes.md)，选择最短查询；调用前读 [命令说明](references/mcp-tools.md) 对应条目，严格按该命令的参数名、类型和枚举。
3. 公众号与视频号使用不同命令和标识。文章续查 offset 可以是非数字游标，按真实 next_cursor 回传；视频号搜索当前只承诺一次结果，不能从响应出现分页字段就推断已具备可靠翻页能力。
4. 检查 MCP isError 与业务 success=true、code=200，直接解析本次响应。仅把用户输入或实际返回的 ID、链接和分页上下文接到下一步，不猜标识或拼签名。
5. 已返回信息够用就整理，缺字段才补查。分页仅按真实支持的协议继续，去重并在达到范围、无更多、无新条目或上下文重复时停止。
6. 保留 partial、缺字段、降级与缓存信息。先给结论，再给真实样本、查询北京时间、来源和实际范围。指标缺失不补 0，不将评论样本判断当成已核实客户身份。详见 [输出与异常](references/output-and-errors.md)。

## 使用示例

- 搜索视频号上关于厦门旅游的内容，整理标题、作者和实际返回的互动信息。
- 分析这篇公众号文章的正文、配图信息和互动数据。
- 根据这个公众号标识或文章链接，整理它的近期文章与选题。

## 包内资源

- [鉴权入口](references/auth-prompt.md)：本包唯一连接与凭据处理入口。
- [客户端加载](references/client-loading.md)：已有配置但工具未加载时排查。
- [命令说明](references/mcp-tools.md)：参数、返回结构、标识与分页限制。
- [任务链路](references/recipes.md)：按用户目标选择最短调用。
- [输出与异常](references/output-and-errors.md)：完整性核验、停止条件和失败处理。
- [接入说明](references/backend-requirements.md)：授权协议与原生写入校验。
- `scripts/connect_mcp.py`：仅用于鉴权，不执行数据采集。
