"""最小 MCP 服务器：一个查笔记的只读工具，走标准输入输出。只用 Python 标准库。"""
import json
import subprocess
import sys

MODERN, LEGACY = "2026-07-28", "2025-11-25"
INFO = {"name": "notes-server", "version": "1.0.0"}
META = "io.modelcontextprotocol/"

NOTES = {
    "发布流程": "先跑测试，再改版本号，最后打标签。",
    "退款规则": "7 天内没用过权益可以全额退，其他情况找客服。",
    "值班安排": "周一到周五轮流，周末看群公告。",
}

TOOLS = [{
    "name": "search_notes",
    "description": "按关键字查团队笔记，返回标题和正文。不确定叫什么时，用更短的词。",
    "inputSchema": {
        "type": "object",
        "properties": {"keyword": {"type": "string", "description": "要找的词，比如：退款"}},
        "required": ["keyword"],
        "additionalProperties": False,
    },
    "annotations": {"readOnlyHint": True},
}]


class RpcError(Exception):
    def __init__(self, code, message, data=None):
        super().__init__(message)
        self.body = {"code": code, "message": message, **({"data": data} if data else {})}


def text_result(text, is_error=False):
    return {"content": [{"type": "text", "text": text}], "isError": is_error}


def search_notes(arguments):
    keyword = arguments.get("keyword") if isinstance(arguments, dict) else None
    if not isinstance(keyword, str) or not keyword.strip():
        return text_result("keyword 要填一个非空的词，比如：退款", is_error=True)
    hits = [f"{title}：{body}" for title, body in NOTES.items() if keyword.strip() in title + body]
    return text_result("\n".join(hits) or f"没找到“{keyword}”。现有标题：{'、'.join(NOTES)}")


def handle(method, params):
    if method == "initialize":  # 老客户端会先握手，新版规范已经去掉这一步
        return {"protocolVersion": LEGACY, "capabilities": {"tools": {}}, "serverInfo": INFO}
    if method == "ping":  # 也是老版本才有
        return {}
    if method == "server/discover":
        return {"supportedVersions": [MODERN], "capabilities": {"tools": {}},
                "ttlMs": 60000, "cacheScope": "public"}
    if method == "tools/list":
        return {"tools": TOOLS, "ttlMs": 60000, "cacheScope": "public"}
    if method == "tools/call":
        if params.get("name") != "search_notes":
            raise RpcError(-32602, f"没有 {params.get('name')} 这个工具")
        return search_notes(params.get("arguments"))
    raise RpcError(-32601, f"不支持 {method}")


class Server:
    def __init__(self):
        self.legacy = False  # 握过手的是老客户端，之后的请求不带版本信息

    def check_version(self, method, params):
        """新版每个请求都要自带协议版本和客户端能力，缺了就拒绝。"""
        if method == "initialize":
            self.legacy = True
        if self.legacy:
            return
        meta = params.get("_meta") or {}
        version = meta.get(META + "protocolVersion")
        if version is None or META + "clientCapabilities" not in meta:
            raise RpcError(-32602, "_meta 里缺少协议版本或客户端能力")
        if version != MODERN:
            raise RpcError(-32022, "Unsupported protocol version",
                           {"supported": [MODERN], "requested": version})

    def reply(self, line):
        """收一行，回一行。通知没有 id，不用回。"""
        try:
            request = json.loads(line)
        except ValueError:
            return {"jsonrpc": "2.0", "error": {"code": -32700, "message": "不是合法的 JSON"}}
        if not isinstance(request, dict) or not isinstance(request.get("method"), str):
            return {"jsonrpc": "2.0", "error": {"code": -32600, "message": "不是合法的请求"}}
        if "id" not in request:
            return None
        params = request.get("params") if isinstance(request.get("params"), dict) else {}
        try:
            self.check_version(request["method"], params)
            result = handle(request["method"], params)
        except RpcError as error:
            return {"jsonrpc": "2.0", "id": request["id"], "error": error.body}
        if not self.legacy:
            result = {"resultType": "complete", **result, "_meta": {META + "serverInfo": INFO}}
        return {"jsonrpc": "2.0", "id": request["id"], "result": result}


def serve():
    server = Server()
    for line in sys.stdin:  # 对方关掉输入，循环就结束，进程自己退出
        answer = server.reply(line) if line.strip() else None
        if answer:
            print(json.dumps(answer, ensure_ascii=False), flush=True)  # 标准输出只放协议消息


def demo():
    """扮演客户端：把自己当子进程启动，发四条消息，打印来回内容。"""
    meta = {META + "protocolVersion": MODERN, META + "clientCapabilities": {}}
    calls = [("server/discover", {}), ("tools/list", {}),
             ("tools/call", {"name": "search_notes", "arguments": {"keyword": "退款"}}),
             ("tools/call", {"name": "search_notes", "arguments": {"keyword": "报销"}})]
    lines = [json.dumps({"jsonrpc": "2.0", "id": i, "method": m, "params": {**p, "_meta": meta}},
                        ensure_ascii=False) for i, (m, p) in enumerate(calls, 1)]
    done = subprocess.run([sys.executable, __file__], input="\n".join(lines) + "\n",
                          capture_output=True, text=True, encoding="utf-8", timeout=10)
    for (method, _), line in zip(calls, done.stdout.splitlines()):
        result = json.loads(line)["result"]
        names = [tool["name"] for tool in result.get("tools", [])]
        shown = result.get("supportedVersions") or names or result["content"][0]["text"]
        print(f"{method:<16} {shown}")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
        serve()
