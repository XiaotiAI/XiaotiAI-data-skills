---
slug: "xt-twitter"
name: xt-twitter
display_name: X数据助手
display_name_en: X (Twitter) Data Assistant
description: "X（Twitter／推特） 公开帖子搜索与账号动态分析。用户要按行业/关键词找推文、查看帖子正文与互动数据、分析评论会话、整理账号公开帖子、研究品牌讨论或产品反馈时使用；收到 x.com／twitter.com 帖子链接、tweetId、真实账号 ID 要查真实数据时也应调用（X / Twitter / 推特 / 评论分析 / 品牌讨论 / 账号对标 / 竞品研究）。仅处理公开数据，不支持粉丝名单、私信、发帖转推、广告后台及全站实时舆情监控。"
description_zh: "X（Twitter／推特） 公开帖子搜索与账号动态分析。用户要按行业/关键词找推文、查看帖子正文与互动数据、分析评论会话、整理账号公开帖子、研究品牌讨论或产品反馈时使用；收到 x.com／twitter.com 帖子链接、tweetId、真实账号 ID 要查真实数据时也应调用（X / Twitter / 推特 / 评论分析 / 品牌讨论 / 账号对标 / 竞品研究）。仅处理公开数据，不支持粉丝名单、私信、发帖转推、广告后台及全站实时舆情监控。"
description_en: "Search and analyze public X/Twitter posts and account timelines. Use for keyword tweet searches, post text and engagement, conversation replies, public account posts, brand discussions, product feedback and competitor content. Trigger on x.com or twitter.com post URLs, tweetId values or real account IDs supplied for data retrieval, discussion analysis or account comparisons. Public data only. Excludes follower lists, messaging, posting/reposting, ad dashboards and platform-wide real-time monitoring."
examples_zh:
- 分析这条 X 推文的观点、公开互动和评论分歧：帖子链接。
- 整理这个 X 账号的近期公开帖子，归纳主题、表达方式与互动表现。
- 根据已找到的品牌相关推文样本，分析用户对产品的疑问和反馈。
- 对比两条 X 推文的正文、点赞转推数据和实际评论，提炼内容差异。
examples_en:
- Analyze this X post and its returned conversation replies to identify recurring product feedback.
- Review the public timeline for this numeric X account restId and summarize recent content themes.
version: 1.0.0
author: 小题
---

# X数据助手

从 X（Twitter／推特）帖子链接、tweetId 或真实账号 restId 获取正文、公开互动指标、评论会话和账号帖子列表，用于品牌讨论、产品反馈、竞品内容与账号动态研究；关键词搜索和独立账号资料按接口实际可用性处理。

## 连接与鉴权

首先读 [鉴权入口](references/auth-prompt.md)。安装、更新、查看文档不发起授权；已有可用连接直接处理原任务，不额外采集探测连接，能力缺失不重复授权。

- 连接名 ai-tool-center，兼容宿主命名空间 ai_tool_center；服务地址 https://middle-aitool.gbotai.cn/mcp。
- 本包业务入口 collect_overseas，按宿主实际工具名调用；command 选子命令，request 传精确参数，不用 Shell／临时 HTTP 直连模拟 MCP。
- WorkBuddy 使用服务端真实返回的链接／二维码授权；scripts/connect_mcp.py 仅处理授权状态与暂存信息，客户端配置由宿主原生文件工具最小合并。其他支持远程 MCP 的宿主按鉴权入口使用用户主动提供的小题 Key。
- 无连接时按鉴权入口引导；已有配置但工具不可见时读 [客户端加载](references/client-loading.md)。Key 不放进业务参数、不写进包或日志、不回显。

## 能力

| 用户目标 | 小题 MCP 子命令 |
| --- | --- |
| 帖子详情 | get_social_post_detail |
| 帖子评论会话 | get_social_post_comments |
| 账号公开帖子 | get_social_user_posts |
| 关键词搜索 | search_social_posts |
| 独立账号资料 | get_social_user_profile |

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

- 分析这条 X 推文的观点、公开互动和评论分歧：帖子链接。
- 整理这个 X 账号的近期公开帖子，归纳主题、表达方式与互动表现。
- 根据已找到的品牌相关推文样本，分析用户对产品的疑问和反馈。
- 对比两条 X 推文的正文、点赞转推数据和实际评论，提炼内容差异。

## 包内资源

- [鉴权入口](references/auth-prompt.md)：本包唯一连接与凭据处理入口。
- [客户端加载](references/client-loading.md)：已配置或已连接但工具不可见时排查。
- [命令说明](references/mcp-tools.md)：本平台参数、返回结构与适用范围。
- [任务链路](references/recipes.md)：按目标选择最短查询与提取步骤。
- [结果与异常](references/output-and-errors.md)：核验、停止条件和错误处理。
- [接入说明](references/backend-requirements.md)：授权协议与原生写入校验；scripts/connect_mcp.py 只用于授权。
