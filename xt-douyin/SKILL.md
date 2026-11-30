---
slug: "xt-douyin"
name: xt-douyin
display_name: 抖音数据助手
display_name_en: Douyin Data Assistant
description: "抖音（Douyin）公开数据搜索与分析。用户要按关键词搜索视频、图文或博主，查询作品详情与互动数据（点赞、评论、分享、收藏）、读取评论内容与附带回复、查看抖音热点、查询博主公开资料与作品列表时使用；收到 douyin.com 作品或主页链接、v.douyin.com 分享短链、作品 ID 或 secUid 要查真实数据时也应调用；适用于爆款研究、短视频选题、达人对标、竞品内容分析与评论需求洞察。不提供 TikTok 数据、私信发布、直播与商品数据、粉丝名单、星图及创作者后台数据。"
description_zh: "抖音（Douyin）公开数据搜索与分析。用户要按关键词搜索视频、图文或博主，查询作品详情与互动数据（点赞、评论、分享、收藏）、读取评论内容与附带回复、查看抖音热点、查询博主公开资料与作品列表时使用；收到 douyin.com 作品或主页链接、v.douyin.com 分享短链、作品 ID 或 secUid 要查真实数据时也应调用；适用于爆款研究、短视频选题、达人对标、竞品内容分析与评论需求洞察。不提供 TikTok 数据、私信发布、直播与商品数据、粉丝名单、星图及创作者后台数据。"
description_en: "Search and analyze public Douyin data. Use for keyword searches of videos, image posts or creators, post details and engagement, comments and included replies, Douyin trends, public creator profiles and posts; also trigger on douyin.com post/profile URLs, v.douyin.com share links, post IDs or secUid values supplied for real-data queries. Supports viral content research, video topic planning, creator comparisons, competitor analysis and comment demand insights. Excludes TikTok, messaging/publishing, live streams, commerce data, follower lists, Xingtu and creator dashboards."
examples_zh:
  - 搜索抖音上关于厦门旅游的视频，整理选题、文案和互动表现。
  - 分析这个抖音作品的互动数据与评论需求。
  - 分析这个抖音博主的公开主页与近期作品。
examples_en:
  - Search Douyin videos about travel in Xiamen and summarize their content and engagement.
  - Analyze this Douyin post and its comments using the supplied URL.
  - Analyze this Douyin creator profile and recent public posts.
version: 1.0.0
author: 小题
---

# 抖音数据助手

通过小题AI工具中心 MCP 搜索抖音视频、图文与博主，获取作品详情、评论、公开主页资料与作品列表，结合抖音热点完成内容调研、爆款研究和竞品分析。

## 连接与鉴权

先读 [鉴权入口](references/auth-prompt.md)。安装、更新、查看技能文档不发起授权。复用当前可用的小题连接，不因业务能力缺失重复授权。

- 依赖连接：`ai-tool-center`，兼容宿主命名空间 `ai_tool_center`；服务地址 `https://middle-aitool.gbotai.cn/mcp`。
- 业务入口：`collect_domestic`，具体子命令填入 `command`，参数放进 `request`。使用当前宿主实际暴露的工具名，不通过 Shell 或临时 HTTP 直连替代已提供的 MCP 工具。
- WorkBuddy 使用小题服务端返回的链接／二维码授权；Python 3.11+ 授权脚本只处理授权状态与暂存信息，客户端配置由原生文件工具最小合并。其他支持远程 MCP 的宿主按鉴权入口使用用户主动提供的 Key。
- 无可用连接时只按鉴权入口完成引导，等待用户后续回复并检查真实工具后继续原任务。配置已存在但工具未加载时读 [客户端加载](references/client-loading.md)。
- 小题 Key 只用于连接认证，不填入业务请求的 token、cookies 或其他字段，不打包或回显凭据。

## 能力

| 用户目标 | 小题 MCP 子命令 |
| --- | --- |
| 关键词搜视频／筛选时间、排序、时长 | search_dy_videos |
| 关键词搜图文作品 | search_dy_images |
| 关键词找博主 | search_dy_users |
| 已知作品 ID 查详情与互动 | get_dy_video_detail |
| 作品链接／分享短链解析 | fetch_content_detail，plant=dy |
| 视频评论与实际附带的回复 | get_dy_video_comments |
| 已知 secUid 查公开用户资料 | get_dy_user_profile |
| 完整主页链接解析与资料摘要 | parse_dy_user_summary |
| 博主公开作品列表 | get_douyin_user_posts |
| 抖音热点列表 | HotTopic，plants=[dy] |

范围不包含商品详情／评价、直播间／弹幕／送礼、粉丝与关注名单、收藏／喜欢列表、独立二级回复分页、星图报价与画像、抖音指数趋势、创作者后台、DOU+ 投放或余额查询。不把粉丝总数当作粉丝名单，不把搜索样本当作全站榜单。遇到范围外任务按当前实际工具定义说明支持情况，不照搬其他服务的端点。

不发布、删除、点赞、关注或私信，不索要抖音登录 Cookie，不处理私有数据或绕过访问限制。媒体链接以实际返回为准，不承诺无水印、最高画质或永久下载。定时监测、外部表格写入及视听转写需要宿主额外能力，不能只靠本包数据命令声称完成。

## 额度不足

小题 MCP 明确返回余额不足、额度不足、可用额度耗尽、insufficient_balance、insufficient_quota 或对应的 402 提示时，无论提示位于 MCP isError、业务 code／msg／message 或 HTTP 响应中，都停止新增调用，保留已经取得的结果与未完成任务进度，并向用户完整发送：

> 小题AI工具额度不足，请前往 [小题官网](https://xt.gbotai.cn/) 充值。充值完成后回复「已充值」，我会继续刚才的任务。

充值提示必须带上方可点击的官网链接，不能只说“额度不足”或“去官网查看”。不把额度不足当作鉴权失败，不引导重新授权或反复重试；用户回复“已充值”后复用现有连接，在原任务范围内从必要断点继续。其他限流、权限或网络错误按其真实原因处理，不能一律提示充值。

## 执行

1. 采用用户已给的关键词／链接／ID、数量与时间范围；缺少必要输入再询问。未指定数量时取一个结果页并说明范围，不自动全量采集。
2. 连接可用后按 [任务链路](references/recipes.md) 选最短调用方案，调用前读 [命令说明](references/mcp-tools.md) 对应小节。ID／链接已明确时不为验证连接额外先搜索。
3. 严格使用本命令的参数键与枚举。作品详情用 videoId，资料用 secUid，主页作品用 sec_user_id；这些键不能互换。fetch_content_detail 的平台是 dy。
4. 直接解析本次 MCP 响应，检查 isError 与业务 success=true、code=200；只将真实返回的 ID、链接和分页上下文接到下一步。搜索博主卡片的 raw_data 可能是 JSON 字符串，先解析后取字段。
5. 缺字段才补详情；需要评论时单独查评论，本次验证的抖音详情即使开启 include_comments 仍无评论列表，不能承诺一步取齐。
6. 按用户范围分页、去重并记录实际进度。图文搜索没有可用页码字段，不能假装翻页；主页作品续查同时使用最新游标与会话。停止条件与异常见 [输出与异常](references/output-and-errors.md)。
7. 先给结论，再给真实样本和来源，标注查询北京时间、筛选范围及样本量。缺失字段标“未返回”；播放量返回 0 时不能推断真实零播放。区分事实、样本计算与判断，不用文案冒充完整口播或实际镜头分析。

## 使用示例

- 搜索抖音上关于厦门旅游的视频，整理选题、文案和互动表现。
- 分析这个抖音作品的内容信息、互动数据和评论需求：作品链接。
- 分析这个抖音博主的公开主页与近期作品：主页链接。
- 搜索抖音上的厦门旅行图文，整理内容角度和配图信息。
- 查看抖音热点，挑选适合本地生活账号的选题方向。

## 包内资源

- [鉴权入口](references/auth-prompt.md)：连接引导与凭据处理。
- [客户端加载](references/client-loading.md)：已有配置但工具不可见时排查。
- [命令说明](references/mcp-tools.md)：十个实际命令、精确参数、枚举、返回结构和分页限制。
- [任务链路](references/recipes.md)：搜索、作品、评论、博主与热点分析。
- [输出与异常](references/output-and-errors.md)：结果核验、缺失指标、停止条件及错误处理。
- [接入说明](references/backend-requirements.md)：授权协议、命令与原生写入校验。
- `scripts/connect_mcp.py`：仅用于鉴权，不负责业务查询。
