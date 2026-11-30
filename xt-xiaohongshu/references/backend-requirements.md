# 小题授权协议与客户端接入

`scripts/connect_mcp.py` 用于发起小题授权、领取连接信息及校验客户端配置。需要 Python 3.11+，仅使用标准库，不负责业务数据查询。按 auth-prompt.md 执行对应动作，不后台轮询。

## 服务端约定

| 动作 | 小题官网接口 | 输入／返回约定 |
| --- | --- | --- |
| 发起 | `POST https://xt.gbotai.cn/api/integrations/workbuddy/authorization/start` | 输入 `code_challenge`；200 响应的 `data` 含 64 位字母数字 `request_id`、HTTPS `authorization_url`、未来 Unix 秒数 `expires_at`，可含 `qr_code_url` |
| 领取一次 | `POST https://xt.gbotai.cn/api/integrations/workbuddy/authorization/claim` | 输入 `request_id`、`code_verifier`；200 响应的 `data` 含 `name="ai-tool-center"`、`url="https://middle-aitool.gbotai.cn/mcp"`、非空 `key` |
| 等待／过期 | 同上 | 202 且 `status="authorization_pending"` 表示待授权；HTTP 410 表示过期 |

服务响应须符合上表协议；不符合时停止，不自行补字段、拼授权链接或换其他鉴权服务。授权链接和二维码仅接受 `https://xt.gbotai.cn` 来源；二维码可能缺省。

## 客户端命令

在技能根目录运行；当前环境 `python` 不是 Python 3.11+ 时使用已确认的兼容解释器。自定义 `--config-path` 时每条命令保持一致。

```sh
python scripts/connect_mcp.py --client workbuddy --begin
```

发出服务端链接与二维码后结束本轮，等用户回复“已授权”。确认原生文件工具、实际配置目标和权限可用后，才执行：

```sh
python scripts/connect_mcp.py --client workbuddy --finish --native-write-confirmed
python scripts/connect_mcp.py --client workbuddy --check-native-write
```

两条命令依次运行；只有 finish 返回 `NATIVE_WRITE_REQUIRED` 且 check 返回 `NATIVE_WRITE_READY` 时才进入原生合并步骤。按 auth-prompt.md 从暂存协议数据中仅取连接地址和 Key，保留其他服务与设置，不能用 Shell 写配置。随后执行：

```sh
python scripts/connect_mcp.py --client workbuddy --verify-native-write
```

只有校验通过才说明配置保存；工具是否加载仍需用户重开、信任后在真实会话中验证。

## 保密与失败

私有状态目录 `~/.xt-mcp-authorizations/` 不属于技能资源，不打包、不提交、不输出。领取开始前保存阶段状态，网络不确定或任务已消费时不自动再次领取。原生合并前校验配置指纹，合并后校验语义摘要；冲突时保留用户文件并停止。

授权状态、配置保存状态和工具可用状态分别确认。配置校验通过后，仍须检查客户端是否已加载并启用小题AI工具中心，不能仅凭配置文件存在就宣布连接可用。
