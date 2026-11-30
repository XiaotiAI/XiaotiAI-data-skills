---
slug: "xt-tiktok-shop-product-assistant"
name: "xt-tiktok-shop-product-assistant"
version: "1.0.0"
displayName: "TikTok Shop商品助手｜商品搜索 / 商品列表 / 关键词找品、商品标题与商品ID整理、价格与评分字段采集、卖家与店铺字段整理、销量提示字段、地区商品研究、海外电商选品、竞品商品线索、跨境电商"
display_name_en: "TikTok Shop Product Assistant"
summary: "TikTok Shop 商品搜索与跨境选品助手：关键词找商品、商品列表、标题与商品ID、价格评分、卖家店铺字段和销量提示整理。"
license: MIT
description: "TikTok Shop 公开商品搜索与跨境选品。支持按关键词搜索商品列表，整理商品标题、商品ID、价格、评分、卖家/店铺字段、销量提示和其他本次实际返回的公开字段，并在 Schema 支持时按地区条件查询；适用于 TikTok Shop / TikTok电商 / 商品搜索 / 关键词找品 / 商品列表 / 商品标题 / 商品ID / 价格整理 / 评分整理 / 卖家信息 / 店铺字段 / 海外选品 / 竞品商品研究 / 跨境电商等请求。仅处理公开商品信息；销量提示不等于准确销量，不扩展为视频、达人、直播、广告或卖家后台。"
description_zh: "TikTok Shop 公开商品搜索与跨境选品。支持关键词搜商品、商品列表采集、商品标题与商品ID整理、价格评分字段、卖家与店铺字段、销量提示和地区条件整理；仅处理公开商品信息，不提供准确销量，不扩展为视频、达人、直播、广告或卖家后台。"
description_en: "Search public TikTok Shop product listings for product discovery, overseas market research and cross-border selection. Organize returned titles, prices, ratings, seller fields and other public data; excludes TikTok posts, creators, live commerce, ads, seller backends and accurate sales volume."
examples_zh:
  - 搜索 TikTok Shop 上的厨房收纳用品，整理商品标题、价格、评分和卖家字段。
  - 搜索 TikTok Shop 上的手机支架，整理商品ID、商品标题、价格、评分和店铺字段。
  - 搜索 TikTok Shop 美国站的户外用品，整理当前返回的商品列表和销量提示。
  - 研究 TikTok Shop 上的家居小商品，提炼公开竞品选品线索。
  - 搜索海外电商商品时，按当前返回的地区和字段整理候选商品，不打开详情。
examples_en:
  - Search TikTok Shop for kitchen organizers and organize returned product fields.
  - Search TikTok Shop phone stands and organize product IDs, titles, prices, ratings and shop fields.
  - Search TikTok Shop products for the US market and show the returned list with sales prompts.
  - Research public TikTok Shop listings for overseas product selection.
tags: ["TikTok Shop", "TikTok电商", "TikTok Shop选品", "商品搜索", "关键词找品", "商品列表", "列表采集", "商品标题", "商品ID", "价格整理", "评分整理", "卖家信息", "店铺字段", "销量提示", "地区商品", "海外选品", "竞品选品", "跨境选品", "跨境电商", "海外商品研究", "商品资料"]
author: "小题"
language: "zh-CN"
---

# TikTok Shop 商品助手

整理 TikTok Shop 公开商品信息，支持关键词找品、商品列表整理、价格评分卖家字段分析和跨境选品研究。

## 简介

TikTok Shop 公开商品搜索与跨境选品助手，面向 TikTok Shop 运营、跨境电商选品、采购和海外商品研究场景。当前以关键词搜索和商品列表整理为主要可交付能力。

## 详细功能

- **关键词找品**：搜索 TikTok Shop 商品，整理当前返回的商品候选列表。
- **商品列表整理**：整理标题、价格、评分、卖家和其他实际返回字段；页面配置、样式字符串和推荐位等无关内容不作为商品事实输出。
- **公开字段分析**：按实际返回结果整理价格、评分、卖家和营销标签等信息，不把平台提示解释为准确销量或商业承诺。
- **跨境选品研究**：按市场、关键词和实际返回结果整理海外电商商品资料，辅助初步选品和竞品研究。

不扩展为 TikTok 视频、达人、直播、广告、卖家后台、GMV 或准确销量分析；当前主要提供关键词搜索和列表整理。

## 安装方式

在 GitHub 仓库中下载 ZIP 或克隆仓库后按目录安装。安装完成后，按照 `INSTALL.md` 和 `references/auth-prompt.md` 完成客户端连接；连接成功后再提交商品关键词或市场条件。

## 使用场景

- **TikTok Shop 运营 → 搜索厨房收纳用品 → 关键词搜索并整理商品列表 → 交付当前返回的商品候选。**
- **跨境选品师 → 搜索目标商品 → 整理实际返回的列表字段 → 交付候选商品和缺失项。**
- **海外市场研究人员 → 研究东南亚户外用品 → 搜索商品并按实际结果整理 → 交付公开商品候选和缺失项。**

## 0. 使用前硬前置

用户提出业务任务时，先读取 [鉴权与连接](references/auth-prompt.md)，检查当前会话真实工具列表，确认可用的商品搜索 command：

- `search_tiktok_shop_products`
- 详情和比较当前不纳入普通任务路由，不自动调用。

调用前必须读取当前工具 Schema。当前工具声明只确认两个 command 名；request 字段、字段类型、required 关系、商品 ID 类型、国家/市场字段、分页字段和返回结构尚未下发。若目标客户端没有展开 Schema，应在 Schema Gate 停止，不用经验字段试探。工具不可见时按客户端引导连接并结束本轮。

## 1. Agent Decision Tree

### 1.0 MCP 优先与公开检索降级

1. 能由当前 MCP 正常完成的任务，优先使用 MCP。
2. MCP 返回工具错误、解析失败、超时、5xx 或业务失败时，停止本次 MCP 调用，不循环重试。
3. 如果用户只是需要公开商品资料，且当前客户端提供公开网络检索能力，可以改用公开网页结果，并明确说明来源已切换为公开网络。
4. 公开网络结果不能替代精确商品详情、实时价格、库存、评分、SKU、卖家或地区字段；无法等价完成时直接返回失败并结束。

每次请求按以下顺序执行，不跳过连接、Schema 和结果验证：

1. **用户意图识别**：识别用户是否需要关键词商品搜索或列表整理。
2. **能力边界检查**：如果用户要当前未开放的详情、比较，或视频、达人、直播、广告、店铺后台、GMV、准确销量或账号运营，直接说明不支持并停止。
3. **连接状态检查**：读取 [鉴权与连接](references/auth-prompt.md)，检查当前真实工具；工具不可见时只完成连接引导。
4. **Recipe 匹配**：读取 [Recipe 索引](references/recipes/_index.md)，按完整目标匹配，不因“商品”一个词就自动走搜索加详情。
5. **参数检查**：读取 [原子命令索引](references/atoms/_index.md)、[参数映射](references/param-mappings.md) 和实时工具 Schema，核对字段、类型、必填关系和商品标识来源。
6. **最小调用计划**：当前普通路由只执行关键词搜索；不自动进入详情或比较。
7. **工具执行**：使用当前已连接的商品数据工具，只传 Schema 明确允许的 request 字段。
8. **响应验证与输出**：先检查 `isError`，读取结构化结果，按实际字段输出，不把空结果解释为不存在。
9. **停止规则**：完成用户范围、字段无法确认、结果为空、额度/权限/限流或服务错误时停止新增调用。

## 2. Recipe 索引与按需加载

先读 [Recipe 索引](references/recipes/_index.md)，再只读 [TikTok Shop Recipe](references/recipes/tiktok-shop.md) 命中的段落：

- 关键词商品搜索；
- 详情和比较 Recipe 仅供后端恢复后的复测，不进入普通用户路由；

调用前读取 [原子命令索引](references/atoms/_index.md)、[参数映射](references/param-mappings.md) 和 [工具与参数说明](references/mcp-tools.md)，返回后读取 [输出与异常](references/output-and-errors.md)。

## 3. 最小调用与结果处理

- 使用当前已连接的 TikTok Shop 数据工具，通过 `command` 选择子命令，参数放在 `request` 中；
- 只使用实时 Schema 明确允许的 request 字段；
- 商品标识必须来自用户或本次真实返回，不从标题、链接片段或数组位置推断；
- 先检查 `isError`，优先读取 `structuredContent`，没有时才解析文本结果；
- 只解释实际返回字段，缺失字段写“本次未返回”；
- 不把商品结果扩展为 TikTok 视频、达人、直播、广告、店铺后台、准确销量或自动监控。

## 4. 输出规范

读取 [输出、分页与异常](references/output-and-errors.md) 后交付：先给结论，再列实际商品信息；标注关键词、商品标识、站点、页码和样本范围；不输出 Key、Cookie、Token、认证配置或原始异常堆栈。

## 5. 使用示例

> 搜索 TikTok Shop 上的厨房收纳用品，整理当前一页商品结果，不用打开详情。

> 搜索 TikTok Shop 上的便携手机支架，整理当前一页商品结果。
