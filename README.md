<p align="center">
  <img src="https://img.shields.io/badge/Skills-17-6366f1?style=for-the-badge&logo=robotframework&logoColor=white" alt="17 个 Skills">
  <img src="https://img.shields.io/badge/首发版本-1.0.0-ec4899?style=for-the-badge&logo=semanticrelease&logoColor=white" alt="首发版本 1.0.0">
  <img src="https://img.shields.io/badge/License-MIT-f59e0b?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="MIT License">
</p>

<h1 align="center">🌐 XiaotiAI Data Skills</h1>

<p align="center">
  <strong>面向商品研究、货源筛选、内容分析与公开数据查询的 Agent Skills 集合</strong>
</p>

<p align="center">
  <a href="https://github.com/XiaotiAI/XiaotiAI-data-skills">🛒 GitHub 仓库</a> ·
  <a href="./skills.json">📚 Skills 索引</a> ·
  <a href="https://agentskills.io">📖 Agent Skills 标准</a>
</p>

---

## 📌 项目简介

XiaotiAI Data Skills 将不同平台的数据查询能力拆分成 17 个独立 skill，帮助支持 Agent Skills 的 AI 客户端完成商品选品、货源研究、账号对标、内容分析和评论洞察。

官网：[XT HARNESS HUB](https://xt.gbotai.cn/)：让你的 Agent 一键接入模型、数据与全套营销能力，从选题、竞品到内容创作和数据回收，快速变身懂运营的营销专家。

本仓库主要负责三件事：

1. 提供可下载、可复制的 skill 目录；
2. 用统一的 `SKILL.md`、`_meta.json` 和 `skills.json` 管理名称、版本和目录；
3. 将各平台的连接、参数、调用流程和结果边界记录在对应的 `references/` 文件中。

> 本仓库是 skill 文件的发布与维护仓库，不是一个独立运行的 API 服务，也不提供统一的命令行程序。

## ✨ 功能特性

- 🛒 **商品与货源研究**：支持 Amazon、1688、AliExpress、TikTok Shop 等场景；
- 📱 **社交与内容研究**：覆盖小红书、抖音、TikTok、Instagram、Facebook、微博、X、YouTube 等平台；
- 🔎 **多种研究入口**：关键词、平台链接、商品 ID、ASIN、店铺/账号标识和图片地址，具体以对应 skill 支持范围为准；
- 🧩 **按需加载**：先读取 `SKILL.md`，再按任务加载 `references/` 中的参数、Recipe 和异常处理说明；
- 📦 **独立使用**：每个 skill 目录结构完整，可以从整仓库中单独复制，或使用 Git 的稀疏检出只获取目标目录；GitHub 网页的 `Download ZIP` 会下载整个仓库。
- 🔐 **认证边界清晰**：认证和连接方式写在各 skill 的说明中，密钥、Cookie、Token 不进入仓库。

## 🚀 快速开始

### 1. 获取仓库

```bash
git clone https://github.com/XiaotiAI/XiaotiAI-data-skills.git
cd XiaotiAI-data-skills
```

如果只需要一个 skill，可以使用 Git 稀疏检出。例如只获取 1688 货源助手：

```bash
git clone --filter=blob:none --no-checkout https://github.com/XiaotiAI/XiaotiAI-data-skills.git
cd XiaotiAI-data-skills
git sparse-checkout init --cone
git sparse-checkout set xt-1688-sourcing-assistant
git checkout main
```

不使用 Git 时，也可以先下载整个 ZIP，再只复制需要的 skill 目录。GitHub 网页目前没有直接下载单个文件夹的 `Download ZIP` 按钮。

### 2. 查看可用 skill

```bash
find . -mindepth 2 -maxdepth 2 -name SKILL.md | sort
```

也可以直接查看 [`skills.json`](./skills.json) 中的完整索引。

### 3. 安装到你的 Agent

本仓库不规定所有 Agent 共用同一个安装路径。请根据所使用的客户端，将需要的 skill 目录复制到该客户端的 skills 目录，并阅读对应的 `INSTALL.md`。

例如，只使用 Amazon 商品助手时，选择：

```text
xt-amazon-product-assistant/
├── SKILL.md
├── INSTALL.md
├── _meta.json
└── references/
```

安装完成后，还需要按该 skill 的鉴权说明连接对应工具或服务；“文件已复制”不等于“工具已经加载”。

## 🧪 使用方法

安装并加载对应 skill 后，直接向 AI Agent 描述任务即可。下面是示例，实际能力以对应 `SKILL.md` 为准。

### 商品与货源

```text
搜索可一件代发的收纳箱货源，整理商品、价格和供应商候选。
```

```text
根据这张图片找相似货源，只列出实际返回的商品，不要自动补商品详情。
```

```text
查看这个 Amazon 商品的详情、评分和热门评论样本，缺失字段标为未返回。
```

### 社交与内容研究

```text
搜索小红书上关于厦门旅游的笔记，整理选题和内容特点。
```

```text
分析这个 YouTube 视频的标题、简介、评论和可用字幕，区分事实与分析。
```

```text
研究这个品牌在 Instagram / X 上的公开内容和用户反馈，不要抓取私密信息。
```

### 使用时的基本规则

1. 先确认目标平台和 skill 是否匹配；
2. 先读取入口和参数说明，再决定是否调用工具；
3. 只使用用户提供或真实响应返回的 ID、URL 和图片地址；
4. 只解释实际返回字段，不把推测写成事实；
5. 结果为空、字段缺失、鉴权失败或工具不可见时，明确说明并停止扩展调用。

## 📦 Skills 清单

### 🛒 商品与货源研究

| Skill | 目录 | 主要用途 |
|---|---|---|
| Amazon 商品助手 | [xt-amazon-product-assistant](./xt-amazon-product-assistant/) | 商品搜索、ASIN 详情、类目、畅销榜、评论样本 |
| 1688 货源助手 | [xt-1688-sourcing-assistant](./xt-1688-sourcing-assistant/) | 关键词找货、以图找货、店铺、工厂、供应商 |
| 速卖通商品助手 | [xt-aliexpress-product-assistant](./xt-aliexpress-product-assistant/) | 商品搜索、商品列表、价格、评分、跨境选品 |
| TikTok Shop 商品助手 | [xt-tiktok-shop-product-assistant](./xt-tiktok-shop-product-assistant/) | 商品搜索、商品 ID、价格、评分、店铺字段 |

### 📱 社交与内容数据

| Skill | 目录 | 主要用途 |
|---|---|---|
| 小红书数据助手 | [xt-xiaohongshu](./xt-xiaohongshu/) | 笔记、博主、互动数据、评论与内容研究 |
| 抖音数据助手 | [xt-douyin](./xt-douyin/) | 视频、博主、互动数据、评论、热点研究 |
| TikTok 数据助手 | [xt-tiktok](./xt-tiktok/) | 海外视频、达人、评论、品牌和竞品研究 |
| 快手数据助手 | [xt-kuaishou](./xt-kuaishou/) | 视频、互动数据、评论、热榜和公开作品 |
| YouTube 数据助手 | [xt-youtube](./xt-youtube/) | 视频、频道、评论、字幕和内容分析 |
| Instagram 数据助手 | [xt-instagram](./xt-instagram/) | 帖子、Reels、账号、Hashtag 和互动研究 |
| Facebook 数据助手 | [xt-facebook](./xt-facebook/) | 公开帖子、主页内容、互动与评论洞察 |
| 微博数据助手 | [xt-weibo](./xt-weibo/) | 微博、互动数据、评论、热搜与热点研究 |
| X 数据助手 | [xt-twitter](./xt-twitter/) | 帖子、账号动态、评论会话和品牌讨论 |
| LinkedIn 数据助手 | [xt-linkedin](./xt-linkedin/) | 公开履历、公司资料、职位和招聘研究 |
| Threads 数据助手 | [xt-threads](./xt-threads/) | 公开账号、帖子、互动与话题研究 |
| Reddit 数据助手 | [xt-reddit](./xt-reddit/) | 社区帖子、评论树、口碑和用户需求分析 |
| 微信数据助手 | [xt-wechat-optimized](./xt-wechat-optimized/) | 公众号文章、视频号公开内容、评论研究 |

## 🖥️ 环境与前置条件

### 必需条件

- Git，或能够下载 GitHub 仓库 ZIP 的方式；
- 一个支持加载本地 Agent Skills 的 AI 客户端；
- 对应 skill 的目录被复制到客户端可扫描的 skills 路径；
- 对应连接器、MCP 工具或数据服务已经在客户端中加载。

### 连接与认证

不同 skill 的连接方式可能不同，请以对应目录中的以下文件为准：

- `INSTALL.md`：安装和连接检查；
- `references/auth-prompt.md`：鉴权提示和登录流程；
- `references/client-loading.md`：连接已配置但工具不可见时的排查；
- `references/mcp-tools.md`：工具、命令和参数说明。

仓库不保存 API Key、Cookie、Token 或用户凭证。不要把这些内容提交到 GitHub，也不要把它们写入 README、Issue 或日志。

### 不需要的条件

本仓库没有统一要求的 Python 包、Node.js 包或本地 API 服务。是否需要额外依赖，取决于具体 skill 和当前客户端的连接方式。

## ❓ 常见问题

### Q1：GitHub 仓库克隆下来后就能直接运行吗？

不能直接一概而论。GitHub 负责分发 skill 文件，AI 客户端还需要能够加载对应目录，并且对应的连接器或工具必须可见。如果目标 skill 提供 `INSTALL.md`，请按其中步骤检查；如果没有，请参照该目录的 `SKILL.md` 和 `references/` 下的连接说明完成配置。

### Q2：需要一次安装全部 17 个 skill 吗？

不需要。建议只安装当前任务需要的平台 skill，减少上下文和工具干扰。

### Q3：为什么文件已经复制，但 Agent 仍然找不到 skill？

依次检查：

1. 目录是否放在客户端实际扫描的 skills 路径；
2. `SKILL.md` 是否位于 skill 目录根部；
3. 当前会话是否重新加载了 skills；
4. 对应连接器和工具是否已加载；
5. 是否需要新建会话或按客户端要求刷新。

### Q4：为什么查询结果为空或字段不完整？

skill 只会整理本次真实返回的数据。结果可能受关键词、平台公开范围、ID 有效性、分页、权限、限流或上游字段变化影响。缺失字段应标记为“未返回”，不能自行补全。

### Q5：这些 skill 能不能下单、付款或操作店铺后台？

不能。本项目中的商品和平台 skill 主要用于公开信息查询、研究和整理，不执行下单、付款、订单管理、私信、发帖或店铺后台操作。

## 🧭 目录结构

```text
XiaotiAI-data-skills/
├── README.md                  # 项目说明、安装、示例和 FAQ
├── LICENSE                   # MIT License
├── .gitignore                # 临时文件和敏感文件排除规则
├── skills.json               # 17 个 skill 的统一索引
│
├── xt-amazon-product-assistant/
│   ├── SKILL.md              # skill 入口、能力边界和决策流程
│   ├── INSTALL.md            # 安装和连接检查
│   ├── _meta.json            # slug、版本和 GitHub 地址
│   └── references/           # 参数、Recipe、输出和异常处理
│
├── xt-1688-sourcing-assistant/
└── ...                       # 其他独立 skill 目录
```

## 🤝 贡献与更新

欢迎提交 Issue 或 Pull Request。修改已有 skill 时，建议按以下顺序检查：

1. 更新 `SKILL.md` 的能力范围、边界和示例；
2. 更新对应 `references/` 中的参数、Recipe 或异常处理；
3. 同步更新 `_meta.json` 的 `version`、`homepage` 和 `repository`；
4. 同步更新根目录 `skills.json`；
5. 检查 README 中的目录链接、命令和版本说明；
6. 确认没有提交 API Key、Cookie、Token、个人信息或临时日志。

新增 skill 时，请使用新的独立目录，并至少提供 `SKILL.md`、`_meta.json` 和必要的 `references/`。不要为了让 README 看起来完整而编写未经验证的接口数量、字段路径或平台能力。

## 📄 许可证

本项目采用 [MIT License](./LICENSE)，版权主体为 XiaotiAI。

---

<p align="center">
  <sub>Made with ❤️ by XiaotiAI</sub>
</p>
