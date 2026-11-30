# 安装与加载检查

本 Skill 依赖当前宿主已经连接并暴露 XT MCP 的 `collect_commerce` 工具。安装后以当前客户端真实工具列表和 Schema 为准，不把任何完整工具名当作唯一入口。

## 安装后

1. 检查 Skill 是否显示；
2. 检查当前会话是否能看到操作名为 `collect_commerce` 的工具，并确认 `command` 枚举包含 `search_tiktok_shop_products` 与 `get_tiktok_shop_product_detail`；
3. 两者都正常后再处理 TikTok Shop 商品查询；
4. 如果配置已保存但工具不可见，读取 `references/client-loading.md`；
5. 如果完全没有连接，读取 `references/auth-prompt.md`，按当前宿主发送对应的完整连接引导并结束本轮。

安装、更新和查看文档不发起授权；已有有效连接直接复用，不重复授权。

本 Skill 不要求用户把 Key 粘贴到聊天中，不在 Skill 文件中保存 Key，不携带或执行旧版授权脚本。WorkBuddy 使用新版「小题工具中心」连接器；豆包工作按 `references/auth-prompt.md` 的 Key 配置与可选代配流程处理。

## WorkBuddy 连接流程

工具不可见时，打开当前聊天输入框最左侧的 **＋** →「连接器」，搜索并连接「小题工具中心」，完成官网登录授权后回复「已连接」。Agent 会重新检查 `collect_commerce` 和两个 TikTok Shop command；已连接时不重复授权。

如果回复「已连接」后工具仍不可见，读取 `references/client-loading.md`，按 WorkBuddy 当前提示重新加载或新建会话；不要执行旧版 Python 脚本、重复创建连接器或重复授权。

## 更新已有安装

升级或备份时，不要在 `~/.workbuddy/skills/` 内保留同名目录或 `xt-tiktok-shop-product-assistant.bak-*` 备份目录。请将旧目录移到该目录之外，再安装本包；同一 skills 目录内存在多个同 slug 目录可能导致客户端加载旧版本。
