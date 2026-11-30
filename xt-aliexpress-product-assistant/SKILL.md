---
slug: "xt-aliexpress-product-assistant"
name: "xt-aliexpress-product-assistant"
version: "1.0.0"
displayName: "AliExpress（速卖通）商品助手｜商品搜索 / 商品列表 / 关键词找品、标题与链接整理、商品ID提取、促销价与评分字段整理、销量字段查询、排序与分页结果整理、海外商品研究、竞品选品、跨境选品"
display_name_en: "AliExpress Product Assistant"
summary: "AliExpress（速卖通）商品搜索与跨境选品助手：关键词找商品、商品列表采集、标题与链接整理、商品ID提取、促销价、评分和销量字段整理、排序分页结果查看、海外商品研究和竞品选品。"
license: MIT
description: "AliExpress（速卖通）公开商品搜索与跨境选品。支持按关键词搜索商品、整理当前返回的商品列表、提取商品标题、商品ID、商品链接、促销价、评分和销量字段，并按已支持的排序或分页条件查看结果；适用于速卖通 / AliExpress / 商品搜索 / 关键词找品 / 商品列表 / 商品标题 / 商品链接 / 商品ID / 促销价 / 评分 / 销量字段 / 排序 / 分页 / 海外商品研究 / 竞品选品 / 跨境电商等请求。仅处理公开商品信息；促销价、展示价和销量字段按本次返回如实展示，不代表确定成交价或准确销量；不支持订单、广告、卖家后台或自动监控。"
description_zh: "AliExpress（速卖通）公开商品搜索与跨境选品。支持关键词搜商品、商品列表采集、商品标题与链接整理、商品ID提取、促销价、评分和销量字段整理，以及已支持的排序和分页结果查看；仅处理公开商品信息，不支持订单、广告、卖家后台、准确销量或自动监控。"
description_en: "Search public AliExpress product listings for product discovery, market research and cross-border selection. Organize returned titles, prices, ratings, sales and other public fields, without claiming accurate sales volume or access to orders, ads or seller backends."
examples_zh:
  - 搜索速卖通上的便携榨汁杯，整理商品标题、促销价、评分和销量字段。
  - 搜索速卖通上的无线耳机，整理商品ID、标题、商品链接、促销价、评分和销量字段。
  - 搜索旅行收纳用品，返回当前一页商品列表并标注缺失字段。
  - 搜索海外便携小家电，整理当前返回的商品候选和竞品线索。
  - 搜索同类商品时，按当前可用的排序或分页条件整理结果，不打开详情。
examples_en:
  - Search AliExpress for portable blenders and organize titles, prices, ratings and sales fields.
  - Search AliExpress wireless earbuds and organize item IDs, titles, links, promotion prices, ratings and sales fields.
  - Search travel organizers and show one returned page with missing fields marked.
tags: ["AliExpress", "速卖通", "速卖通选品", "商品搜索", "关键词找品", "商品列表", "列表采集", "商品标题", "商品ID", "商品链接", "促销价", "价格整理", "评分整理", "销量字段", "排序查询", "分页查询", "结果整理", "跨境电商", "海外商品研究", "竞品选品", "竞品商品研究"]
author: "小题"
language: "zh-CN"
---

# AliExpress 速卖通商品助手

整理速卖通公开商品信息，支持关键词找品、商品列表整理、价格评分字段分析和跨境选品研究。

## 简介

AliExpress（速卖通）公开商品搜索与跨境选品助手，面向速卖通运营、跨境电商选品、采购和海外市场研究场景。当前以关键词搜索和商品列表整理为主要可交付能力。

## 详细功能

- **关键词找品**：按商品词、品类词或使用场景搜索速卖通商品，整理当前返回的候选列表。
- **商品列表采集**：整理商品标题、商品ID、商品链接和其他实际返回字段，支持按当前结果查看一页商品。
- **价格与评分整理**：提取实际返回的促销价、评分和销量字段；缺失字段单独标注。
- **排序与分页结果**：在实时 Schema 支持时传递排序或分页条件，不猜测未确认的枚举值。
- **海外商品与竞品研究**：按关键词整理海外商品线索和竞品候选，辅助初步跨境选品。

不支持订单、广告、卖家后台、准确销量或自动监控；当前主要提供关键词搜索和列表整理。

## 安装方式

在 GitHub 仓库中下载 ZIP 或克隆仓库后按目录安装。安装完成后，按照 `INSTALL.md` 和 `references/auth-prompt.md` 完成客户端连接；已连接后可以直接提交商品关键词或市场条件。

## 使用场景

- **速卖通运营 → 寻找便携榨汁杯 → 关键词搜索商品 → 交付一页商品候选及实际返回字段。**
- **商品研究人员 → 先搜索目标商品 → 整理实际返回的列表字段 → 交付候选商品和缺失项。**
- **市场研究人员 → 研究欧洲市场旅行收纳用品 → 搜索商品并整理公开结果 → 交付候选清单和研究备注。**

## 0. 使用前硬前置

用户提出业务任务时，先读取 [鉴权与连接](references/auth-prompt.md)，检查当前会话真实工具列表，确认可用的商品搜索 command：

- `search_aliexpress_products`
- 详情和比较当前不纳入普通任务路由，不自动调用。

调用前必须读取当前工具 Schema。当前工具声明只确认两个 command 名；request 字段、字段类型、required 关系、商品 ID 类型、站点/分页字段和返回结构尚未下发。若目标客户端没有展开 Schema，应在 Schema Gate 停止，不用经验字段试探。工具不可见时按客户端引导连接并结束本轮。

## 1. Agent Decision Tree

### 1.0 MCP 优先与公开检索降级

1. 能由当前 MCP 正常完成的任务，优先使用 MCP。
2. MCP 返回工具错误、解析失败、超时、5xx 或业务失败时，停止本次 MCP 调用，不循环重试。
3. 如果用户只是需要公开商品资料，且当前客户端提供公开网络检索能力，可以改用公开网页结果，并明确说明来源已切换为公开网络。
4. 公开网络结果不能替代精确商品详情、实时价格、库存、评分、SKU 或卖家字段；无法等价完成时直接返回失败并结束。

每次请求按以下顺序执行，不跳过连接、Schema 和结果验证：

1. **用户意图识别**：识别用户是关键词搜索、单商品详情、多个商品比较还是跨境选品整理。
2. **能力边界检查**：如果用户要当前未开放的详情、比较，或订单、广告、卖家后台、准确销量、自动监控，直接说明不支持并停止。
3. **连接状态检查**：读取 [鉴权与连接](references/auth-prompt.md)，检查当前真实工具；工具不可见时只完成连接引导。
4. **Recipe 匹配**：读取 [Recipe 索引](references/recipes/_index.md)，按完整目标匹配，不因“商品”一个词就自动走搜索加详情。
5. **参数检查**：读取 [原子命令索引](references/atoms/_index.md)、[参数映射](references/param-mappings.md) 和实时工具 Schema，核对字段、类型、必填关系和商品标识来源。
6. **最小调用计划**：当前普通路由只执行关键词搜索；不自动进入详情或比较。
7. **工具执行**：使用当前已连接的商品数据工具，只传 Schema 明确允许的 request 字段。
8. **响应验证与输出**：先检查 `isError`，读取结构化结果，按实际字段输出，不把空结果解释为不存在。
9. **停止规则**：完成用户范围、字段无法确认、结果为空、额度/权限/限流或服务错误时停止新增调用。

## 2. Recipe 索引与按需加载

先读 [Recipe 索引](references/recipes/_index.md)，再只读 [AliExpress Recipe](references/recipes/aliexpress.md) 命中的段落：

- 关键词商品搜索；
        - 详情和比较 Recipe 仅供后端恢复后的复测，不进入普通用户路由；

调用前读取 [原子命令索引](references/atoms/_index.md)、[参数映射](references/param-mappings.md) 和 [工具与参数说明](references/mcp-tools.md)，返回后读取 [输出与异常](references/output-and-errors.md)。

## 3. 最小调用与结果处理

- 使用当前已连接的速卖通数据工具，通过 `command` 选择子命令，参数放在 `request` 中；
- 只使用实时 Schema 明确允许的 request 字段；
- 商品标识必须来自用户或本次真实返回，不从标题、链接片段或数组位置推断；
- 先检查 `isError`，优先读取 `structuredContent`，没有时才解析文本结果；
- 只解释实际返回字段，缺失字段写“本次未返回”；
- 不把商品结果扩展为订单、广告、卖家后台、准确销量或自动监控。

## 4. 输出规范

读取 [输出、分页与异常](references/output-and-errors.md) 后交付：先给结论，再列实际商品信息；标注关键词、商品标识、站点、页码和样本范围；不输出 Key、Cookie、Token、认证配置或原始异常堆栈。

## 5. 使用示例

> 搜索速卖通上的便携榨汁杯，整理当前一页商品结果，不用打开详情。

> 搜索速卖通上的便携榨汁杯，整理当前一页商品结果。
