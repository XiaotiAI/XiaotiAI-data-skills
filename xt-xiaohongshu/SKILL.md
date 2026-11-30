---
slug: "xt-xiaohongshu"
name: xt-xiaohongshu
display_name: 小红书数据助手
display_name_en: Xiaohongshu Data Assistant
description: "小红书（Xiaohongshu／RED／XHS）公开数据搜索与分析。用户要按关键词搜索图文或视频笔记、搜索博主、提取笔记正文与图片/视频信息、查询互动数据（点赞、收藏、评论）、读取评论与附带回复、查看博主公开资料与主页作品时使用；收到 xiaohongshu.com 笔记或主页链接、xhslink.com／xhslink.cn 分享短链、真实笔记 ID 或用户 ID 要查真实数据时也应调用；适用于种草调研、爆款笔记研究、达人对标、竞品内容分析与评论需求洞察。不提供私信发布、粉丝名单、商品详情与评价、小红书热榜、蒲公英报价与商业化数据。"
description_zh: "小红书（Xiaohongshu／RED／XHS）公开数据搜索与分析。用户要按关键词搜索图文或视频笔记、搜索博主、提取笔记正文与图片/视频信息、查询互动数据（点赞、收藏、评论）、读取评论与附带回复、查看博主公开资料与主页作品时使用；收到 xiaohongshu.com 笔记或主页链接、xhslink.com／xhslink.cn 分享短链、真实笔记 ID 或用户 ID 要查真实数据时也应调用；适用于种草调研、爆款笔记研究、达人对标、竞品内容分析与评论需求洞察。不提供私信发布、粉丝名单、商品详情与评价、小红书热榜、蒲公英报价与商业化数据。"
description_en: "Search and analyze public Xiaohongshu (RED/XHS) data. Use for keyword image/video note searches, creator searches, note text and media extraction, likes/saves/comments, comments and included replies, public creator profiles and posts; also trigger on xiaohongshu.com note/profile URLs, xhslink.com or xhslink.cn share links, or real note/user IDs supplied for data queries. Supports seeding research, viral note research, creator comparisons, competitor analysis and comment demand insights. Excludes messaging/publishing, follower lists, product details/reviews, Xiaohongshu hot lists and Pugongying commercial analytics."
examples_zh:
  - 搜索小红书上关于厦门旅游的笔记，整理选题和内容特点。
  - 分析这篇小红书笔记的正文、互动数据和评论反馈：<笔记链接>。
  - 分析这个博主的主页和近期作品：<主页链接>。
examples_en:
  - Search Xiaohongshu notes about travel in Xiamen and summarize their content patterns.
  - Analyze this note and its comments using the supplied note URL.
  - Analyze this creator profile and recent posts using the supplied profile URL.
version: 1.0.0
author: 小题
---

# 小红书数据助手

通过小题AI工具中心 MCP 搜索小红书笔记与博主，获取笔记详情、评论、账号资料和作品列表，依据真实数据完成内容调研与分析。

## 连接与鉴权

首先读取 @references/auth-prompt.md。这是本包唯一鉴权入口。安装、更新、查看文档时不发起授权。

- 依赖连接：`ai-tool-center`（兼容宿主命名空间 `ai_tool_center`）。服务地址：`https://middle-aitool.gbotai.cn/mcp`。
- 所需业务工具：`collect_domestic`。通过 `command` 选择子命令，参数放在 `request` 中。读取 @references/mcp-tools.md 后调用。
- 所需鉴权：小题鉴权。WorkBuddy 使用服务端链接／二维码授权；其他支持远程 MCP 的客户端按鉴权入口使用用户主动提供的小题 Key。
- 已有可用工具就直接执行业务，不重复授权。不因缺少某项业务能力重新连接。
- 无可用连接时仅完成接入引导并结束本轮；收到用户后续回复后检查实际工具，再继续原任务。
- WorkBuddy 授权辅助脚本需要 Python 3.11+，仅用标准库；领取后的客户端配置由原生文件工具最小合并。已连接后查询数据无需执行脚本。
- Key 仅用于客户端连接器的认证头，不作为任何业务命令的 `token`、`cookies` 或查询参数。不在本包、报告或日志中保存凭据。

## 能力与边界

| 用户目标 | 小题 MCP 子命令 | 说明 |
| --- | --- | --- |
| 关键词搜索笔记 | `xhs_keywordSearchWork` | 按当前 Schema 选择时间、排序与笔记类型 |
| 已知笔记详情 | `fetch_content_detail` | `link` 传真实笔记链接，`plant` 为 `xhs`；少量评论快析可同时获取 |
| 已知笔记评论 | `get_xhs_note_comments` | `noteId` 必填；可指定评论排序，按返回游标分页，利用自带回复 |
| 关键词找博主 | `get_xhs_user_by_keyword` | 取得公开候选用户资料 |
| 主页资料与身份解析 | `parse_xhs_user_summary` | `url` 传完整主页链接 |
| 主页作品列表 | `get_user_notes` | `userId` 来自用户或真实返回，`plant` 为 `xhs` |
| 搜索其他平台热点 | `HotTopic` | 获取百度、B 站、抖音、微博热点，注明真实平台来源；不含小红书热榜 |

本技能不提供商品详情／评价、独立话题 Feed、收藏列表、独立子评论分页、蒲公英报价／商业化指标、余额查询。一级评论自带 `sub_comment_count` 和 `sub_comments`，可分析已返回的回复；这不代表已取得全部楼中楼。遇到范围外目标时说明能力限制；小题服务提供新能力时，按实际工具定义使用。不能将公开主页指标当作蒲公英数据，也不能把搜索结果当作商品或话题专用接口。

不发布、删除、点赞、收藏、关注或私信；不请求用户的小红书登录 Cookie，不处理私有数据或绕过访问限制。

## 额度不足

小题 MCP 明确返回余额不足、额度不足、可用额度耗尽、insufficient_balance、insufficient_quota 或对应的 402 提示时，无论提示位于 MCP isError、业务 code／msg／message 或 HTTP 响应中，都停止新增调用，保留已经取得的结果与未完成任务进度，并向用户完整发送：

> 小题AI工具额度不足，请前往 [小题官网](https://xt.gbotai.cn/) 充值。充值完成后回复「已充值」，我会继续刚才的任务。

充值提示必须带上方可点击的官网链接，不能只说“额度不足”或“去官网查看”。不把额度不足当作鉴权失败，不引导重新授权或反复重试；用户回复“已充值”后复用现有连接，在原任务范围内从必要断点继续。其他限流、权限或网络错误按其真实原因处理，不能一律提示充值。

## 执行流程

1. 明确用户目标、输入链接／关键词、数量和时间范围。用户已给出的要求直接采用；无数量时默认一个结果页并在输出注明。不要自动全量采集。
2. 按鉴权入口检查实际工具。连接可用后，读取 @references/recipes.md 选择最短查询链路。
3. 阅读 @references/mcp-tools.md 对应条目的枚举、示例和分页映射。少量评论快析优先使用详情附带评论；需指定评论排序或逐页采集时用评论命令。实时定义有明确变化时以其为准，不搬用其他服务的参数。
4. 只把用户提供或本次工具确实返回的链接、ID、游标传给下一步。不预设 JSON 字段路径，不编造链接、签名、ID 或分页游标。保留真实链接中的必要访问参数。
5. 调用后先查 MCP `isError`，再检查业务 `success=true` 且 `code=200`。从本次 `structuredContent` 或文本 JSON 直接读取结果，不把工具名推测为本地 JSON 文件。
6. 按真实响应提取字段、去重、筛选。只有缺少用户所需字段时才补详情；分页按用户指定范围继续，不自动遍历全部页面。
7. 按 @references/output-and-errors.md 处理失败并输出。真实样本不足时报告已取得数量及原因，不补造结果。

## 输出要求

- 先给结论，再给支持结论的真实笔记、博主或评论样本及来源链接。
- 标注“小题AI工具中心 MCP”、查询时间、关键词／账号、筛选范围和实际样本量；服务返回来源信息时保留，不宣称平台官方接口。
- 标题、正文、作者、发布时间、赞藏评等只输出实际取得的字段；缺失记“未返回”，不能当作 0。
- 区分事实、计算结果和分析判断；互动率等计算需写清分子、分母，缺少必要数据时不计算。
- 仅处理任务所需的公开信息，对无关个人联系方式脱敏；不输出 Key、Cookie、Token 或完整认证配置。
- 链式调用、停止条件、断点记录及错误处理详见 @references/output-and-errors.md。

## 使用示例

- 搜索小红书上关于厦门旅游的笔记，整理选题和内容特点。
- 分析这篇小红书笔记的正文、互动数据和评论反馈：<笔记链接>。
- 分析这个博主的主页和近期作品：<主页链接>。

## 包内资源

- @references/auth-prompt.md：唯一鉴权流程。
- @references/client-loading.md：配置已存在但工具未加载时读取。
- @references/backend-requirements.md：小题授权协议与客户端接入命令。
- @references/mcp-tools.md：小题 MCP 命令、精确参数名与示例。
- @references/recipes.md：搜索、笔记、评论、博主查询链路。
- @references/output-and-errors.md：输出格式、分页与异常处理。
- `scripts/connect_mcp.py`：仅在鉴权入口要求的阶段执行；不负责业务数据查询。
