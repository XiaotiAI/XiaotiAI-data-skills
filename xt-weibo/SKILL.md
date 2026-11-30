---
slug: "xt-weibo"
name: xt-weibo
display_name: 微博数据助手
display_name_en: Weibo Data Assistant
description: "微博（Weibo）公开数据搜索与分析。用户要按关键词搜索微博、查询单条微博的互动数据（转发、评论、点赞）、读取评论内容、查看微博热搜与热点话题、获取已知用户的公开微博列表时使用；收到 weibo.com 微博链接或用户主页链接、UID 要查真实数据时也应调用；适用于热点选题、品牌讨论研究、竞品内容分析与评论需求洞察。不提供私信发布、粉丝名单、独立用户搜索与完整资料、商业投放及全量舆情监控。"
description_zh: "微博（Weibo）公开数据搜索与分析。用户要按关键词搜索微博、查询单条微博的互动数据（转发、评论、点赞）、读取评论内容、查看微博热搜与热点话题、获取已知用户的公开微博列表时使用；收到 weibo.com 微博链接或用户主页链接、UID 要查真实数据时也应调用；适用于热点选题、品牌讨论研究、竞品内容分析与评论需求洞察。不提供私信发布、粉丝名单、独立用户搜索与完整资料、商业投放及全量舆情监控。"
description_en: "Search and analyze public Weibo data. Use for keyword post searches, individual post engagement (reposts, comments and likes), comment content, Weibo trends and hot topics, and public posts from known users; also trigger on weibo.com post/profile URLs or UIDs supplied for real-data queries. Supports topic planning, brand discussion research, competitor content analysis and comment demand insights. Excludes messaging/publishing, follower lists, standalone user search or complete profiles, commercial advertising and comprehensive social listening."
examples_zh:
  - 搜索微博上关于厦门旅游的讨论，整理内容主题、作者和实际返回的互动数据。
  - 分析这条微博的互动指标与评论反馈。
  - 查看微博热点，筛选适合本地生活账号的选题。
examples_en:
  - Query public Weibo content through Xiaoti MCP and summarize the actual returned data.
version: 1.0.0
author: 小题
---

# 微博数据助手

搜索微博内容，查询互动指标、评论、已知用户公开微博和微博热点，为热点选题、讨论研究和竞品分析提供数据。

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
| 关键词搜索微博 | search_weibo_posts |
| 已知用户公开微博 | get_weibo_user_posts |
| 单条微博互动指标 | get_weibo_post_stats |
| 微博评论 | get_weibo_post_comments |
| 微博热点 | HotTopic，plants=["wb"] |

不提供独立微博正文详情／任意短链解析、独立用户搜索／完整资料、粉丝关注名单、转发明细、独立楼中楼、全量话题 Feed、商业投放或后台管理。正文优先来自实际搜索与主页结果。

不发布、删除、点赞、关注或私信，不请求平台登录 Cookie、不读取私人数据或绕过访问限制。持续监测、文件生成、外部表格写入、视频视听分析需宿主另有能力，不能仅凭本包查询命令声称完成。

## 额度不足

小题 MCP 明确返回余额不足、额度不足、可用额度耗尽、insufficient_balance、insufficient_quota 或对应的 402 提示时，无论提示位于 MCP isError、业务 code／msg／message 或 HTTP 响应中，都停止新增调用，保留已经取得的结果与未完成任务进度，并向用户完整发送：

> 小题AI工具额度不足，请前往 [小题官网](https://xt.gbotai.cn/) 充值。充值完成后回复「已充值」，我会继续刚才的任务。

充值提示必须带上方可点击的官网链接，不能只说“额度不足”或“去官网查看”。不把额度不足当作鉴权失败，不引导重新授权或反复重试；用户回复“已充值”后复用现有连接，在原任务范围内从必要断点继续。其他限流、权限或网络错误按其真实原因处理，不能一律提示充值。

## 执行

1. 采用用户已提供的真实关键词、标识／链接、数量和范围，缺少必要输入时再询问。默认一个结果页，不自动全量采集。
2. 连接可用后读 [任务链路](references/recipes.md)，选择最短查询；调用前读 [命令说明](references/mcp-tools.md) 对应条目，严格按该命令的参数名、类型和枚举。
3. 搜索关键词字段是 query；评论与指标用 status_id；用户主页用 uid。评论 sort_type 只接受字符串 0／1，未确认含义时省略。搜索和评论可为 partial=true，个别目标解析失败不能解释为没有数据。
4. 检查 MCP isError 与业务 success=true、code=200，直接解析本次响应。仅把用户输入或实际返回的 ID、链接和分页上下文接到下一步，不猜标识或拼签名。
5. 已返回信息够用就整理，缺字段才补查。分页仅按真实支持的协议继续，去重并在达到范围、无更多、无新条目或上下文重复时停止。
6. 保留 partial、缺字段、降级与缓存信息。先给结论，再给真实样本、查询北京时间、来源和实际范围。指标缺失不补 0，不将评论样本判断当成已核实客户身份。详见 [输出与异常](references/output-and-errors.md)。

## 使用示例

- 搜索微博上关于厦门旅游的讨论，整理内容主题、作者和实际返回的互动数据。
- 分析这条微博的互动指标与评论反馈。
- 查看微博热点，筛选适合本地生活账号的选题。

## 包内资源

- [鉴权入口](references/auth-prompt.md)：本包唯一连接与凭据处理入口。
- [客户端加载](references/client-loading.md)：已有配置但工具未加载时排查。
- [命令说明](references/mcp-tools.md)：参数、返回结构、标识与分页限制。
- [任务链路](references/recipes.md)：按用户目标选择最短调用。
- [输出与异常](references/output-and-errors.md)：完整性核验、停止条件和失败处理。
- [接入说明](references/backend-requirements.md)：授权协议与原生写入校验。
- `scripts/connect_mcp.py`：仅用于鉴权，不执行数据采集。
