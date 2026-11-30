---
slug: "xt-threads"
name: xt-threads
display_name: Threads数据助手
display_name_en: Threads Data Assistant
description: "Threads（Meta Threads） 公开账号搜索与帖子分析。用户要搜索某行业/关键词相关账号、分析博主/品牌/竞品账号（简介、粉丝数）、查看帖子正文与互动数据、做话题研究或内容对标时使用；收到 threads.com／threads.net 帖子或主页链接、公开用户名、真实用户或帖子标识要查真实数据时也应调用（Threads / Meta Threads / 博主搜索 / 账号对标 / 话题研究 / 内容选题）。仅处理公开数据，不支持 Instagram／Reels 查询、粉丝名单、私信及发帖互动。"
description_zh: "Threads（Meta Threads） 公开账号搜索与帖子分析。用户要搜索某行业/关键词相关账号、分析博主/品牌/竞品账号（简介、粉丝数）、查看帖子正文与互动数据、做话题研究或内容对标时使用；收到 threads.com／threads.net 帖子或主页链接、公开用户名、真实用户或帖子标识要查真实数据时也应调用（Threads / Meta Threads / 博主搜索 / 账号对标 / 话题研究 / 内容选题）。仅处理公开数据，不支持 Instagram／Reels 查询、粉丝名单、私信及发帖互动。"
description_en: "Search public Threads (Meta Threads) accounts and analyze posts. Use for industry creators or brand accounts, profile bios and follower counts, post content and engagement, creator/competitor comparisons, topic research and content ideas. Trigger on threads.com or threads.net public profile/post URLs, usernames or real user/post identifiers supplied for public information or post analysis. Public data only. Excludes Instagram/Reels queries, follower lists, messaging and publishing or interaction actions."
examples_zh:
- 在 Threads 上找与 sustainable fashion 相关的公开账号，整理用户名和可用资料。
- 查询这个 Threads 品牌账号的公开简介与粉丝数，分析其内容定位。
- 分析这条 Threads 帖子的正文结构与点赞、回复、转发等实际计数。
- 对比这两条 Threads 帖子的话题与表达方式，为品牌运营提炼选题参考。
examples_en:
- Find public Threads accounts related to sustainable fashion and inspect their public profiles.
- Read this Threads post URL and analyze its text and returned engagement counts.
version: 1.0.0
author: 小题
---

# Threads数据助手

通过 Threads 账号搜索、用户名主页和完整帖子链接，查询公开资料、粉丝数、正文与互动计数，用于海外社交内容调研、品牌与达人账号对标、内容风格分析和选题研究；其他帖子与评论入口按实际接口状态处理。

## 连接与鉴权

首先读 [鉴权入口](references/auth-prompt.md)。安装、更新、查看文档不发起授权；已有可用连接直接处理原任务，不额外采集探测连接，能力缺失不重复授权。

- 连接名 ai-tool-center，兼容宿主命名空间 ai_tool_center；服务地址 https://middle-aitool.gbotai.cn/mcp。
- 本包业务入口 collect_overseas，按宿主实际工具名调用；command 选子命令，request 传精确参数，不用 Shell／临时 HTTP 直连模拟 MCP。
- WorkBuddy 使用服务端真实返回的链接／二维码授权；scripts/connect_mcp.py 仅处理授权状态与暂存信息，客户端配置由宿主原生文件工具最小合并。其他支持远程 MCP 的宿主按鉴权入口使用用户主动提供的小题 Key。
- 无连接时按鉴权入口引导；已有配置但工具不可见时读 [客户端加载](references/client-loading.md)。Key 不放进业务参数、不写进包或日志、不回显。

## 能力

| 用户目标 | 小题 MCP 子命令 |
| --- | --- |
| 账号关键词搜索（V2） | search_threads_profiles_v2 |
| 用户名主页 | get_social_user_profile |
| 帖子链接详情 | get_threads_post_detail_v3 |
| 账号关键词搜索 | search_threads_profiles |
| 热门帖／最新帖 | search_threads_top／search_threads_recent |
| 按 ID 帖子详情 | get_threads_post_detail |
| 通用帖子详情 | get_social_post_detail |
| 按 ID 账号资料 | get_threads_user_profile_by_id |
| 账号帖子列表 | get_social_user_posts |
| 账号回复／转发列表 | get_threads_user_replies／get_threads_user_reposts |
| 帖子评论 | get_social_post_comments |

参数、返回结构与适用范围见 [命令说明](references/mcp-tools.md)。

## 额度不足

小题 MCP 明确返回余额不足、额度不足、可用额度耗尽、insufficient_balance、insufficient_quota 或对应的 402 提示时，停止新增调用，保留已取得结果与未完成任务进度，并完整提示：

> 小题AI工具额度不足，请前往 [小题官网](https://xt.gbotai.cn/) 充值。充值完成后回复「已充值」，我会继续刚才的任务。

必须带可点击官网链接；不把额度不足当作鉴权失败，不重新授权或反复重试。用户回复“已充值”后复用现有连接，从必要断点继续。限流、权限、解析与网络错误按真实原因处理。

## 执行

1. 使用用户已给的真实关键词、链接、ID、数量和范围，缺必要输入再询问。默认一个结果页，不自动全量采集。
2. 连接可用后按 [任务链路](references/recipes.md) 选择最短路径，调用前读 [命令说明](references/mcp-tools.md) 对应条目。根据用户提供的关键词、链接或 ID 选择对应入口，只查询任务需要的数据。
3. command 是本包列出的单个子命令名，精确参数放 request。表中“／”表示可选择的不同命令，不能整段作为 command。通用 get_social_*／search_social_posts 的 platform 按本平台填写，独立命令不擅加字段。
4. 直接解析本次 structuredContent 或文本 JSON：先看 MCP isError，再检查 success=true、code=200，并验证关键字段与原始平台业务状态。响应不是统一 items，按对应结构提取。
5. 只将用户输入或真实返回的 ID、链接、上下文接到下一步。所有 ID 按字符串处理，不把计数当条目，不猜 ID、不拼令牌、不用分享短码替代数字标识。
6. 按已确认协议分页并去重，达到用户范围、无更多、无有效游标、无新增、上下文重复或失败时停止。没有已确认的续查键就说明当前页范围。
7. 按 [结果与异常](references/output-and-errors.md) 输出：先给结论，再给真实样本与来源，标注北京时间、查询范围、实际样本量和缺项。缺字段不补 0；区分原始事实、样本计算与分析判断。

本包不发帖、删除、点赞、关注、转发或私信，不读取私有内容、不请求平台登录 Cookie。文件导出、写外部表格、定时监控和完整视听分析需要宿主另有能力及用户对应任务；仅凭查询命令不能宣称已完成这些工作。

## 使用示例

- 在 Threads 上找与 sustainable fashion 相关的公开账号，整理用户名和可用资料。
- 查询这个 Threads 品牌账号的公开简介与粉丝数，分析其内容定位。
- 分析这条 Threads 帖子的正文结构与点赞、回复、转发等实际计数。
- 对比这两条 Threads 帖子的话题与表达方式，为品牌运营提炼选题参考。

## 包内资源

- [鉴权入口](references/auth-prompt.md)：本包唯一连接与凭据处理入口。
- [客户端加载](references/client-loading.md)：已配置或已连接但工具不可见时排查。
- [命令说明](references/mcp-tools.md)：本平台参数、返回结构与适用范围。
- [任务链路](references/recipes.md)：按目标选择最短查询与提取步骤。
- [结果与异常](references/output-and-errors.md)：核验、停止条件和错误处理。
- [接入说明](references/backend-requirements.md)：授权协议与原生写入校验；scripts/connect_mcp.py 只用于授权。
