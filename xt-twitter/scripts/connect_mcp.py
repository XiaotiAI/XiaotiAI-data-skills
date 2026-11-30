#!/usr/bin/env python3
"""Finite authorization commands. Client configuration is written only by native tools."""
import argparse
import base64
import copy
import hashlib
import json
import math
import os
from pathlib import Path
import re
import secrets
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request

SITE = "https://xt.gbotai.cn"
RESOURCE = "https://middle-aitool.gbotai.cn/mcp"
SERVER = "ai-tool-center"


class Stop(Exception):
    pass


def fail(message):
    raise Stop(message)


def output(status, **fields):
    print(json.dumps({"status": status, **fields}, ensure_ascii=False))


def digest(value):
    return hashlib.sha256(value).hexdigest()


def semantic_hash(value):
    return digest(json.dumps(value, sort_keys=True, ensure_ascii=True,
                             separators=(",", ":"), default=str).encode())


def strict_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            fail("JSON_INVALID: 存在重复字段；停止，不覆盖文件。")
        result[key] = value
    return result


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=strict_object)
    except FileNotFoundError:
        return None


def save_private(path, value):
    temporary = path.with_name(path.name + "." + secrets.token_hex(8) + ".tmp")
    try:
        fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def server_url(value):
    if not isinstance(value, str):
        fail("RESPONSE_INVALID: 缺少服务端授权链接。")
    parsed = urllib.parse.urlsplit(value)
    if (parsed.scheme != "https" or parsed.netloc != "xt.gbotai.cn"
            or parsed.fragment or any(c.isspace() for c in value)):
        fail("RESPONSE_INVALID: 授权链接不属于预期 HTTPS 网站。")
    return value


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def post(endpoint, payload):
    request = urllib.request.Request(SITE + endpoint,
        data=json.dumps(payload).encode(), method="POST",
        headers={"Accept": "application/json", "Content-Type": "application/json"})
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=15) as response:
            status = response.status
            body = json.loads(response.read(), object_pairs_hook=strict_object)
    except urllib.error.HTTPError as error:
        if error.code == 410:
            return "EXPIRED", None
        fail(f"HTTP_ERROR: 授权接口 HTTP {error.code}；停止，不自动重试。")
    except (urllib.error.URLError, TimeoutError, OSError):
        fail("NETWORK_ERROR: 请求未完成；不重试，领取结果可能不确定。")
    if not isinstance(body, dict):
        fail("RESPONSE_INVALID: 授权响应格式无效。")
    if status == 202 and body.get("status") == "authorization_pending":
        return "PENDING", None
    if status != 200 or not isinstance(body.get("data"), dict):
        fail("RESPONSE_INVALID: 授权响应不符合约定。")
    return "OK", body["data"]


def target_path(args):
    if args.config_path:
        if args.project or args.project_mcp_enabled:
            fail("USAGE: 配置路径与项目路径两种方式不可混用。")
        path = Path(args.config_path).expanduser()
    elif args.client == "trae":
        if not args.project or not args.project_mcp_enabled:
            fail("TRAE_PATH_REQUIRED: 提供已确认的 --config-path，或 --project 与 --project-mcp-enabled。")
        project = Path(args.project).expanduser()
        if not project.is_absolute() or not project.is_dir():
            fail("TRAE_PATH_REQUIRED: 项目路径必须是已确认且存在的绝对路径。")
        path = project / ".trae" / "mcp.json"
    else:
        if args.project or args.project_mcp_enabled:
            fail("USAGE: --project 仅用于已启用项目级 MCP 的 TRAE。")
        if args.client == "codex":
            path = Path(os.environ.get("CODEX_HOME") or str(Path.home() / ".codex")) / "config.toml"
        else:
            path = Path.home() / ".workbuddy" / "mcp.json"
    if not path.is_absolute():
        fail("CONFIG_PATH_INVALID: 配置路径必须是已确认的绝对路径。")
    if path.is_symlink():
        fail("CONFIG_PATH_INVALID: 配置为符号链接；先确认实际目标路径。")
    return path.resolve()


class Authorization:
    def __init__(self, args):
        self.args = args
        self.config = target_path(args)
        self.root_key = "mcp_servers" if args.client == "codex" else "mcpServers"
        identity = digest((args.client + "\0" + os.path.normcase(str(self.config))).encode())[:24]
        self.directory = Path.home() / ".xt-mcp-authorizations" / (args.client + "-" + identity)
        self.state_path = self.directory / "authorization.json"
        self.stage_path = self.directory / "connection.json"

    def config_snapshot(self):
        try:
            raw = self.config.read_bytes()
        except FileNotFoundError:
            return {}, "absent"
        value = (tomllib.loads(raw.decode("utf-8-sig")) if self.args.client == "codex"
                 else json.loads(raw.decode("utf-8-sig"), object_pairs_hook=strict_object))
        if not isinstance(value, dict) or not isinstance(value.get(self.root_key, {}), dict):
            fail("CONFIG_INVALID: 客户端配置结构无效；保留原文件。")
        return value, digest(raw)

    def configured(self, config):
        servers = config.get(self.root_key, {})
        return SERVER in servers or "ai_tool_center" in servers

    def unchanged(self, expected):
        config, fingerprint = self.config_snapshot()
        if fingerprint != expected:
            fail("CONFIG_CONFLICT: 配置已变化；保留用户修改，停止写入。")
        return config

    def state(self):
        state = read_json(self.state_path)
        if state is None:
            return None
        if (not isinstance(state, dict) or state.get("client") != self.args.client
                or state.get("config_path") != str(self.config)
                or not re.fullmatch(r"[A-Za-z0-9]{64}", state.get("request_id", ""))
                or not re.fullmatch(r"[A-Za-z0-9._~-]{43,128}", state.get("code_verifier", ""))
                or not isinstance(state.get("expires_at"), (int, float))
                or not math.isfinite(state["expires_at"])
                or not isinstance(state.get("config_fingerprint"), str)
                or state.get("phase") not in {"pending", "claiming", "claimed", "expired"}):
            fail("STATE_INVALID: 本地任务无效；停止，不覆盖。")
        server_url(state.get("authorization_url"))
        if state.get("qr_code_url"):
            server_url(state["qr_code_url"])
        return state

    def show_task(self, state, reused):
        output("AUTHORIZATION_REQUIRED", reused=reused,
               authorization_url=state["authorization_url"],
               qr_code_url=state.get("qr_code_url"), expires_at=state["expires_at"],
               message="完成手机号/邮箱登录后，回到当前客户端回复“已授权”。二维码是网页登录入口，不是微信身份授权。本轮立即结束。")

    def staged(self):
        stage = read_json(self.stage_path)
        if stage is None:
            return None
        state = self.state()
        if (not isinstance(stage, dict) or state is None
                or stage.get("client") != self.args.client
                or stage.get("config_path") != str(self.config)
                or stage.get("request_id") != state["request_id"]
                or stage.get("config_fingerprint") != state["config_fingerprint"]
                or not isinstance(stage.get("expected_config_hash"), str)):
            fail("STAGE_INVALID: 暂存结果与当前任务不匹配；停止。")
        self.connection_entry(stage.get("connection"))
        return stage

    def connection_entry(self, connection):
        if (not isinstance(connection, dict) or connection.get("name") != SERVER
                or connection.get("url") != RESOURCE
                or not isinstance(connection.get("key"), str) or not connection["key"]
                or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in connection["key"])):
            fail("RESPONSE_INVALID: MCP 连接信息无效；未写入客户端配置。")
        header_key = "http_headers" if self.args.client == "codex" else "headers"
        return {"url": connection["url"], header_key: {"Authorization": "Bearer " + connection["key"]}}

    def show_stage(self):
        output("NATIVE_WRITE_REQUIRED", client=self.args.client,
               config_path=str(self.config), staging_path=str(self.stage_path),
               message="结果已暂存，客户端配置尚未写入。先 --check-native-write，再由原生文件工具合并，最后 --verify-native-write；不要展示 Key 或整体复制暂存文件。")

    def begin(self):
        config, fingerprint = self.config_snapshot()
        if self.configured(config):
            output("CONFIG_PRESENT", tools_verified=False)
            return
        if self.staged() is not None:
            self.show_stage()
            return
        state = self.state()
        if state and state["phase"] in {"claiming", "claimed"}:
            fail("CLAIM_UNCERTAIN: 已发起领取但无完整暂存结果；排查实际状态，不重复领取或授权。")
        if state and state["phase"] == "pending" and state["expires_at"] > time.time():
            self.unchanged(state["config_fingerprint"])
            self.show_task(state, True)
            return
        if state and not self.args.renew:
            output("EXPIRED", message="任务已过期；用户明确要求重新授权后使用 --begin --renew。")
            return
        verifier = secrets.token_urlsafe(32)
        challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
        status, data = post("/api/integrations/workbuddy/authorization/start", {"code_challenge": challenge})
        if (status != "OK" or not re.fullmatch(r"[A-Za-z0-9]{64}", data.get("request_id", ""))
                or not isinstance(data.get("expires_at"), (int, float))
                or not math.isfinite(data["expires_at"]) or data["expires_at"] <= time.time()):
            fail("RESPONSE_INVALID: 任务编号或过期时间无效。")
        state = {"client": self.args.client, "config_path": str(self.config),
                 "request_id": data["request_id"], "code_verifier": verifier,
                 "authorization_url": server_url(data.get("authorization_url")),
                 "expires_at": data["expires_at"], "config_fingerprint": fingerprint, "phase": "pending"}
        if data.get("qr_code_url"):
            state["qr_code_url"] = server_url(data["qr_code_url"])
        self.unchanged(fingerprint)
        save_private(self.state_path, state)
        self.show_task(state, False)

    def finish(self):
        if not self.args.native_write_confirmed:
            fail("NATIVE_WRITE_REQUIRED: 先确认原生文件读写工具、目标路径及权限，再传 --native-write-confirmed；不得仅凭脚本可写判断。")
        if self.staged() is not None:
            self.show_stage()
            return
        state = self.state()
        if state is None:
            output("NO_TASK", message="没有待领取任务；先检查真实工具和已有配置。")
            return
        if state["phase"] in {"claiming", "claimed"}:
            fail("CLAIM_UNCERTAIN: 上次领取可能已消费任务；排查实际错误，不再次调用。")
        if state["phase"] == "expired" or state["expires_at"] <= time.time():
            output("EXPIRED")
            return
        config = self.unchanged(state["config_fingerprint"])
        if self.configured(config):
            fail("CONFIG_CONFLICT: 已有连接；先处理客户端加载。")
        # Persist before the single-use request: a crash must not cause automatic re-claim.
        state["phase"] = "claiming"
        save_private(self.state_path, state)
        status, connection = post("/api/integrations/workbuddy/authorization/claim",
                                 {"request_id": state["request_id"], "code_verifier": state["code_verifier"]})
        if status != "OK":
            state["phase"] = "pending" if status == "PENDING" else "expired"
            save_private(self.state_path, state)
            output("AUTHORIZATION_PENDING" if status == "PENDING" else "EXPIRED",
                   message="本轮停止；未授权请完成原页面后再回复，过期则由用户确认重新发起。")
            return
        entry = self.connection_entry(connection)
        expected = copy.deepcopy(config)
        expected.setdefault(self.root_key, {})[SERVER] = entry
        save_private(self.stage_path, {"client": self.args.client, "config_path": str(self.config),
            "request_id": state["request_id"], "config_fingerprint": state["config_fingerprint"],
            "expected_config_hash": semantic_hash(expected), "connection": connection})
        state["phase"] = "claimed"
        save_private(self.state_path, state)
        self.show_stage()

    def check(self):
        stage = self.staged()
        if stage is None:
            fail("NO_STAGED_RESULT: 没有暂存结果；不能写入配置。")
        self.unchanged(stage["config_fingerprint"])
        stage["native_write_checked"] = True
        save_private(self.stage_path, stage)
        output("NATIVE_WRITE_READY", config_path=str(self.config), staging_path=str(self.stage_path),
               message="立即使用原生文件工具最小合并；若配置再次变化则停止。")

    def verify(self):
        stage = self.staged()
        if stage is None or stage.get("native_write_checked") is not True:
            fail("CHECK_REQUIRED: 写入前必须完成 --check-native-write。")
        config, _ = self.config_snapshot()
        if semantic_hash(config) != stage["expected_config_hash"]:
            fail("SAVE_VERIFY_FAILED: 新连接或其他配置与预期不一致；保留当前文件与暂存结果，不自动覆盖或回滚。")
        self.stage_path.unlink()
        self.state_path.unlink()
        output("CONFIG_SAVED_TOOLS_UNVERIFIED", message="配置已保存并核对，暂存凭据已清理。WorkBuddy 请完整退出并重新打开，再在自定义连接器中信任 ai-tool-center；用户回复后核对真实工具再继续原业务。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", choices=("workbuddy", "trae", "codex"), required=True)
    action = parser.add_mutually_exclusive_group(required=True)
    for flag in ("status", "begin", "finish", "check-native-write", "verify-native-write"):
        action.add_argument("--" + flag, action="store_true")
    parser.add_argument("--config-path", help="当前客户端已确认的配置绝对路径")
    parser.add_argument("--project", help="TRAE 已确认的项目绝对路径")
    parser.add_argument("--project-mcp-enabled", action="store_true")
    parser.add_argument("--native-write-confirmed", action="store_true")
    parser.add_argument("--renew", action="store_true")
    args = parser.parse_args()
    if (args.renew and not args.begin) or (args.native_write_confirmed and not args.finish):
        fail("USAGE: --renew 仅配合 --begin；--native-write-confirmed 仅配合 --finish。")
    auth = Authorization(args)
    if args.status:
        config, _ = auth.config_snapshot()
        output("CONFIG_PRESENT" if auth.configured(config) else "NOT_CONFIGURED",
               client=args.client, config_path=str(auth.config), tools_verified=False)
        return
    auth.directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    lock_path = auth.directory / "operation.lock"
    try:
        lock = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        fail("BUSY: 有运行中的操作或遗留锁；核对实际状态，不启动第二次操作。")
    try:
        if args.begin:
            auth.begin()
        elif args.finish:
            auth.finish()
        elif args.check_native_write:
            auth.check()
        else:
            auth.verify()
    finally:
        os.close(lock)
        lock_path.unlink()


if __name__ == "__main__":
    try:
        main()
    except Stop as error:
        output("ERROR", message=str(error))
        sys.exit(1)
    except Exception:
        output("ERROR", message="操作失败；检查文件权限、JSON/TOML 格式、网络或暂存状态。未输出原始错误或凭据。不要重复领取或覆盖用户配置。")
        sys.exit(1)
