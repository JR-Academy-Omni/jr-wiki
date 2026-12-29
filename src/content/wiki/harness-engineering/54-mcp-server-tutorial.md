---
title: "从零写一个 MCP 服务器：不装 SDK，看懂每条消息"
wiki: "harness-engineering"
order: 54
description: "只用 Python 标准库写一个走标准输入输出的 MCP 服务器，对着 2026-07-28 版规范看清发现、列工具、调用工具的每条消息和两类报错。"
---

你照着教程装好 SDK，加个装饰器，工具就出现在客户端里了。挺爽。直到有一天它连不上，日志里躺着一行解析错误，你完全不知道两边到底说了什么。

MCP（Model Context Protocol，模型上下文协议）服务器说白了就是一个收 JSON、回 JSON 的程序。走标准输入输出时，客户端把它当子进程启动，一行发一个请求，它一行回一个答复。只提供工具的话，会三件事就能跑起来：介绍自己、列出工具、执行工具。

这篇只用 Python 标准库写一个查团队笔记的服务器。笔记是写在代码里的三条文字，客户端由脚本自己扮演，这里没有模型，不联网也不花钱。它能证明消息收发和报错处理走得通，证明不了某个真实模型会不会挑对工具、填对参数。

## 为什么要不装 SDK 写一遍？

harness（模型外面那一整层）给模型接工具时，MCP 是一种常见接法。手写一遍，你排错时就知道该看哪一行，审别人的服务器时也知道该问什么。

反过来，有两种情况别手写。要真上线，用[官方 SDK](https://modelcontextprotocol.io/docs/develop/build-server)，协议细节和版本变化交给它。工具只给你自己的一个程序用、也没打算给别的客户端接，直接写个函数就够了，不必套协议。已经接了一堆服务器的人，更该先看[工具太多怎么控制](/wiki/harness-engineering/08-mcp-tool-overload)。

## 消息一来一回长什么样？

每条消息都是 [JSON-RPC 2.0](https://modelcontextprotocol.io/specification/2026-07-28/basic) 格式。请求带 `id`、`method`、`params`，答复带同一个 `id`，里面要么是 `result`，要么是 `error`。没有 `id` 的叫通知，收到了不许回。

截至 2026 年 12 月，这篇对照的是 [2026-07-28 版规范](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。它和上一版比，有个大变化：开头的 `initialize` 握手去掉了。协议变成无状态的，每个请求自己带上协议版本和客户端能力，放在 `params._meta` 里。好比以前进门登记一次就行，现在每次办事都出示证件。

<!-- fig:54-mcp -->
<figure class="hxf"><style>
.hxf{margin:28px 0;padding:16px 12px;border:1px solid var(--jc-hairline,#efe8da);border-radius:20px;background:var(--jc-canvas,#fffef7);color:var(--jc-ink,#1f1b2d)}
.hxf svg{display:block;width:100%;max-width:560px;height:auto;margin:0 auto}
.hxf svg text{font-family:inherit;fill:var(--jc-ink,#1f1b2d)}
.hxf .s{fill:var(--jc-slate,#6b6478)}
.hxf .b{font-weight:650}
.hxf .plain{fill:var(--jc-canvas-pure,#fff);stroke:var(--jc-slate,#6b6478)}
.hxf .coral{fill:var(--jc-wash-coral,#ffefe9);stroke:var(--jc-coral,#ff7a66)}
.hxf .sky{fill:var(--jc-wash-sky,#e8f2ff);stroke:var(--jc-sky,#5daeff)}
.hxf .mint{fill:var(--jc-wash-mint,#dcf6ec);stroke:var(--jc-mint,#3dd9a9)}
.hxf .sun{fill:var(--jc-wash-sunshine,#fff7d6);stroke:var(--jc-sunshine,#ffd43b)}
.hxf .dash{fill:none;stroke:var(--jc-slate,#6b6478);stroke-dasharray:5 5}
.hxf .f-coral{fill:var(--jc-coral,#ff7a66)}.hxf .f-sky{fill:var(--jc-sky,#5daeff)}.hxf .f-mint{fill:var(--jc-mint,#3dd9a9)}.hxf .f-sun{fill:var(--jc-sunshine,#ffd43b)}.hxf .f-line{fill:var(--jc-hairline,#efe8da)}
.hxf .ln{fill:none;stroke:var(--jc-slate,#6b6478);stroke-width:1.8;stroke-linecap:round}
.hxf .hd{fill:var(--jc-slate,#6b6478)}
.hxf figcaption{max-width:560px;margin:0 auto;padding-top:12px;font-size:13px;line-height:1.7;color:var(--jc-slate,#6b6478)}
.hxf-t{position:relative;display:flex;flex-wrap:wrap;gap:8px;margin:0 auto 14px;max-width:560px}
.hxf-t>input{position:absolute;opacity:0;width:1px;height:1px}
.hxf-t>label{padding:9px 14px;border:1px solid var(--jc-slate,#6b6478);border-radius:999px;font-size:14px;line-height:1.4;cursor:pointer;background:var(--jc-canvas-pure,#fff)}
.hxf-t>input:checked+label{background:var(--jc-ink,#1f1b2d);color:var(--jc-canvas-pure,#fff);border-color:var(--jc-ink,#1f1b2d)}
.hxf-t>input:focus-visible+label{outline:3px solid var(--jc-focus,#2563d6);outline-offset:2px}
.hxf-p{display:none;flex-basis:100%;order:9;margin-top:6px}
.hxf-p>.n{margin:10px 0 0;font-size:14px;line-height:1.75}
@media(max-width:600px){.hxf{margin:28px -14px;padding:14px 6px}.hxf figcaption,.hxf-p>.n,.hxf-t{padding-left:8px;padding-right:8px}.hxf-p{margin-left:-8px;margin-right:-8px}}
.hxf-t>input:nth-of-type(1):checked~.hxf-p:nth-of-type(1){display:block}
.hxf-t>input:nth-of-type(2):checked~.hxf-p:nth-of-type(2){display:block}
.hxf-t>input:nth-of-type(3):checked~.hxf-p:nth-of-type(3){display:block}
.hxf-t>input:nth-of-type(4):checked~.hxf-p:nth-of-type(4){display:block}
.hxf-t>input:nth-of-type(5):checked~.hxf-p:nth-of-type(5){display:block}
.hxf-t>input:nth-of-type(6):checked~.hxf-p:nth-of-type(6){display:block}
.hxf-t>input:nth-of-type(7):checked~.hxf-p:nth-of-type(7){display:block}
.hxf-t>input:nth-of-type(8):checked~.hxf-p:nth-of-type(8){display:block}
</style><svg viewBox="0 0 360 378" role="img" aria-label="客户端和服务器三来三回：问支持什么版本、有哪些工具、调用查笔记工具"><rect x="14" y="8" width="120" height="38" rx="12" class="sky" stroke-width="1.6"/><text x="74" y="32.4" font-size="15" text-anchor="middle" class="b">客户端</text><rect x="226" y="8" width="120" height="38" rx="12" class="mint" stroke-width="1.6"/><text x="286" y="32.4" font-size="15" text-anchor="middle" class="b">你的服务器</text><path d="M74 46L74 370" class="ln" stroke-dasharray="5 5"/><path d="M286 46L286 370" class="ln" stroke-dasharray="5 5"/><text x="180" y="72" font-size="14" text-anchor="middle" class="b">server/discover</text><path d="M74 82L280 82" class="ln"/><path d="M286 82L278.0 87.0L278.0 77.0Z" class="hd"/><text x="180" y="100" font-size="13.5" text-anchor="middle" class="s">支持哪个版本？</text><path d="M286 134L80 134" class="ln" stroke-dasharray="5 5"/><path d="M74 134L82.0 129.0L82.0 139.0Z" class="hd"/><text x="180" y="126" font-size="13.5" text-anchor="middle">2026-07-28</text><text x="180" y="178" font-size="14" text-anchor="middle" class="b">tools/list</text><path d="M74 188L280 188" class="ln"/><path d="M286 188L278.0 193.0L278.0 183.0Z" class="hd"/><text x="180" y="206" font-size="13.5" text-anchor="middle" class="s">有哪些工具？</text><path d="M286 240L80 240" class="ln" stroke-dasharray="5 5"/><path d="M74 240L82.0 235.0L82.0 245.0Z" class="hd"/><text x="180" y="232" font-size="13.5" text-anchor="middle">search_notes</text><text x="180" y="284" font-size="14" text-anchor="middle" class="b">tools/call</text><path d="M74 294L280 294" class="ln"/><path d="M286 294L278.0 299.0L278.0 289.0Z" class="hd"/><text x="180" y="312" font-size="13.5" text-anchor="middle" class="s">查一下“退款”</text><path d="M286 346L80 346" class="ln" stroke-dasharray="5 5"/><path d="M74 346L82.0 341.0L82.0 351.0Z" class="hd"/><text x="180" y="338" font-size="13.5" text-anchor="middle">7 天内没用过可以全额退</text></svg><figcaption>实线是请求，虚线是回答。一来一回各占一行 JSON，走标准输入和标准输出。</figcaption></figure>

图里是三来三回：发现、列工具、调用。新版的一个发现请求长这样，实际发送时要压成一行：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "server/discover",
  "params": {
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {}
    }
  }
}
```

| 方法 | 问的是什么 | 回什么 |
|---|---|---|
| `server/discover` | 你支持哪些版本和能力 | 版本、能力 |
| `tools/list` | 有哪些工具 | 名字、说明、参数表 |
| `tools/call` | 用这些参数跑一下 | 工具结果 |

[`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover) 是服务器必须实现的方法，客户端可以先调它，也可以不调。

## 工具怎么声明？

下面几段代码按顺序拼起来就是完整的 `mcp_server.py`。开头是版本号、服务器名字和那三条笔记。

```python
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
```

工具定义是模型唯一能看到的说明书。`description` 写清楚查什么、查不到时怎么办；`inputSchema` 用 JSON Schema 描述参数。

```python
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
```

`annotations` 里的 `readOnlyHint` 是在声明“这个工具只读”。它只是提示：规范要求客户端把这类标注当成不可信信息，除非服务器本身可信。别拿它当权限控制。名字和参数怎么起，见[工具设计那篇](/wiki/harness-engineering/07-agent-tool-design)。

## 工具错误和协议错误有什么区别？

看这个错模型改不改得了。参数填空了、日期格式不对、业务规则不允许，属于工具执行错误：照常回 `result`，带上 `isError: true` 和一句能照着改的话。规范建议客户端把它交给模型，让模型自己修正。

工具名不存在、请求结构不对，属于协议错误，回 JSON-RPC 的 `error`。模型多半靠自己修不好。

```python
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
```

注意报错文字是写给模型看的：“keyword 要填一个非空的词，比如：退款”比一句“参数错误”有用得多。查不到结果时没有标错误，而是把现有标题列出来，给它下一步的线索。

## 三个方法怎么分发？

```python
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
```

`tools/list` 和 `server/discover` 的结果里有两个新版要求的缓存字段：`ttlMs` 告诉客户端多少毫秒内可以当它是新鲜的，`cacheScope` 说中间节点能不能共享缓存。

`initialize` 和 `ping` 是给老客户端留的，新版规范里这两个都已经删掉了。

## 版本信息缺了怎么办？

新版请求的 `_meta` 里，协议版本和客户端能力是必填的。缺任何一个，服务器要回 `-32602`；版本不支持，回 `-32022`，并告诉对方自己支持哪些。

```python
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
```

`legacy` 这个开关是兼容老客户端的取巧做法：见过 `initialize`，后面就不再要求 `_meta`。新版协议本身要求服务器不能依赖同一连接上的先前请求，所以这条记忆只为老版本服务。它也很粗糙：不看对方要的是哪个版本，一律回 `2025-11-25`；开关一旦打开，这个进程就一直按老规矩办。

下面是收一行、回一行的部分。

```python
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
```

新版的每个结果还要带 `resultType`，普通结果填 `complete`。服务器名字和版本放在结果的 `_meta` 里，规范建议每次都带，它是自报的，只适合显示和记日志。

## 日志能用 print 打吗？

不能。走 [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio) 时，标准输出只能放合法的 MCP 消息，一行一条，消息内部不能有换行。调试信息要写到标准错误，在 Python 里是 `print("request received", file=sys.stderr)`，或者用 `logging` 模块。

这是最容易踩的坑：随手加一句 `print` 排错，结果把协议流弄脏了，错上加错。

```python
def serve():
    server = Server()
    for line in sys.stdin:  # 对方关掉输入，循环就结束，进程自己退出
        answer = server.reply(line) if line.strip() else None
        if answer:
            print(json.dumps(answer, ensure_ascii=False), flush=True)  # 标准输出只放协议消息
```

这里唯一写标准输出的 `print` 打的就是协议消息本身。客户端关掉输入后，循环结束，进程自己退出，规范也建议服务器这么做。`ensure_ascii=False` 让中文原样输出，所以入口处要把两条流设成 UTF-8。

## 怎么跑起来看结果？

最后一段让脚本扮演客户端：把自己当子进程启动，发四条消息，打印要点。

```python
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
```

```bash
python3 mcp_server.py --demo
```

我们跑过，输出是：

```text
server/discover  ['2026-07-28']
tools/list       ['search_notes']
tools/call       退款规则：7 天内没用过权益可以全额退，其他情况找客服。
tools/call       没找到“报销”。现有标题：发布流程、退款规则、值班安排
```

想看原始消息，自己喂一行进去。比如故意不带 `_meta`：

```bash
echo '{"jsonrpc":"2.0","id":6,"method":"tools/list"}' \
  | python3 mcp_server.py
```

```text
{"jsonrpc": "2.0", "id": 6, "error": {"code": -32602, "message": "_meta 里缺少协议版本或客户端能力"}}
```

完整代码在 [examples/harness-engineering](https://github.com/JR-Academy-Omni/jr-wiki/tree/main/examples/harness-engineering)。

## 能接到真实客户端和模型上吗？

我们用官方 Python SDK 2.4.1 的客户端连过，能列出并调用工具。那个客户端走的协议是 `2025-11-25`，也就是代码里的老客户端分支；2026-07-28 这条路径是用脚本自己扮演客户端跑的。具体的桌面客户端我们没有接过。

接上真实模型时，服务器这边不用加模型调用。模型在客户端那一侧：客户端用 `tools/list` 拿到工具交给模型，模型选中后客户端发 `tools/call`。你要换的是 `search_notes` 里查 `NOTES` 的部分，改成查你自己的数据，返回格式保持不变。在某个客户端里怎么添加服务器，可以看 [Claude Code 的 MCP 配置](/wiki/claude-code-guide/05-mcp-servers)。

## 跑不通怎么查？

按这个顺序过一遍，可以直接抄进你的项目：

```text
[ ] 单独运行服务器，手喂一行请求，能回一行 JSON
[ ] 标准输出里除了协议消息什么都没有
[ ] 每条请求压在一行里
[ ] 新版请求的 _meta 带了协议版本和客户端能力
[ ] 回 -32601：方法名拼错，或服务器没实现
[ ] 回 -32602：缺 _meta，或工具名不对
[ ] 进程直接退出：看标准错误里的报错栈
```

## 离上线还差什么？

这个服务器故意写得小。鉴权、取消、分页都没做：客户端发来的 `notifications/cancelled` 会被直接忽略。规范还要求服务器校验所有输入、做访问控制、限制调用频率、清理工具输出，这里只检查了 `keyword`，`additionalProperties` 写了也没人执行。

参数类型也别想当然。我们第一版没检查 `arguments` 是不是字典，喂一个字符串进去，进程抛 `AttributeError` 直接退出了。现在 `search_notes` 第一行先看类型，不对就回一句工具错误，服务器接着干活。

笔记内容还会进到模型的上下文里。如果谁都能往笔记里写字，就要当心[提示词注入](/wiki/harness-engineering/26-prompt-injection-agent-security)。另外，调用的答复丢了，工具可能已经执行过，带副作用的工具重试前要想清楚，见[超时、重试和幂等](/wiki/harness-engineering/52-agent-retry-idempotency)。

## 自己改改看

1. 给 `NOTES` 加一条“报销规则”，先猜 `--demo` 第四行变成什么，再跑。
2. 把请求里的版本改成 `1900-01-01`，从 `check_version` 推出错误码和 `data` 内容。
3. 调用时多传一个没声明的参数，比如 `limit`。现在它会被悄悄忽略。改成回一句工具错误，告诉模型只认 `keyword`。

## 今天就能做的一件事

在本地跑一次 `--demo`，再手喂一条缺 `_meta` 的请求。然后打开你正在用的某个 MCP 服务器的代码，搜一下有没有往标准输出打日志。

想把这类动手内容接着学下去，可以[免费注册](/user/sign-up?redirectTo=%2Fwiki%2Fharness-engineering%2F54-mcp-server-tutorial)，学到哪会帮你记住，站里免费的 AI 工程师内容也能一起看。还没理清先后顺序的话，翻翻 [AI 工程师学习路线](/learn/ai-engineer)。

## 参考资料

- [MCP 规范：基础协议](https://modelcontextprotocol.io/specification/2026-07-28/basic)：消息格式、错误码和每个请求必带的字段。
- [MCP 规范：stdio 传输](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio)：分行、日志、关闭进程和新老版本兼容。
- [MCP 规范：工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)：工具定义、两类错误和安全要求。
- [MCP 规范：server/discover](https://modelcontextprotocol.io/specification/2026-07-28/server/discover)：发现请求和答复的完整样子。
- [2026-07-28 版改了什么](https://modelcontextprotocol.io/specification/2026-07-28/changelog)：从老版本迁移前先看这页。
- [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server)：用官方 SDK 写服务器的教程。
