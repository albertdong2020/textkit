"""agent_in_box：在 Agent container 里跑一次 Claude Agent SDK（由 ci_fix.py 启动；第 1 课那份加了 --record-chars）。

这个 container 里：
- 没有真 key：ANTHROPIC_API_KEY 是一个假值，ANTHROPIC_BASE_URL 指向 keyproxy:8080，真 key 由 keyproxy 加上；
- 网络是 Docker 的 --internal 网络，唯一能连到的是 keyproxy（API 8080、CONNECT 3128）；
- 只挂了一份仓库副本 /work（可写）和结果目录 /out（可写），根文件系统只读，用户是 uid 1000。

所以这里放心用 permission_mode="bypassPermissions"：不再一条条审批，边界交给 container。
这正是“沙箱换自主”的意思——阶段二第 2 课靠权限链拦，本课靠 container 拦。

输出：/out/record.json（结果 + 每次工具调用 + 结果摘要）。
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import time
from pathlib import Path

from claude_agent_sdk import (
    AssistantMessage, ClaudeAgentOptions, ResultMessage, SystemMessage, TextBlock,
    ToolResultBlock, ToolUseBlock, UserMessage, query,
)

SYSTEM_PROMPT = (
    "你是一个编程 Agent，工作目录是一个 Python 仓库（textkit）。"
    "用工具读代码、运行测试、修改实现代码，直到任务完成。不要修改 tests/ 下的文件。"
    "完成后用一两句话说明改了什么。"
)
TOOLS = ["Read", "Glob", "Grep", "Edit", "Bash"]


def short(x, n: int = 400) -> str:
    s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + f"…（共 {len(s)} 字符）"


def result_text(block: ToolResultBlock) -> str:
    c = block.content
    if isinstance(c, list):
        return "\n".join(p.get("text", "") for p in c if isinstance(p, dict))
    return c or ""


async def run(task: str, model: str, max_turns: int, budget: float, out: Path, chars: int = 600) -> dict:
    options = ClaudeAgentOptions(
        cwd="/work",
        system_prompt=SYSTEM_PROMPT,
        tools=TOOLS,
        allowed_tools=TOOLS,
        permission_mode="bypassPermissions",
        setting_sources=[],
        model=model,
        max_turns=max_turns,
        max_budget_usd=budget,
    )
    rec: dict = {"task": task, "model": model, "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
                 "tool_calls": [], "texts": []}
    pending: dict[str, dict] = {}
    t0 = time.monotonic()
    try:
        async for msg in query(prompt=task, options=options):
            if isinstance(msg, SystemMessage) and msg.subtype == "init":
                d = msg.data
                rec["init"] = {k: d.get(k) for k in ("apiKeySource", "model", "permissionMode", "tools", "cwd")}
            elif isinstance(msg, AssistantMessage):
                for b in msg.content:
                    if isinstance(b, ToolUseBlock):
                        call = {"id": b.id, "name": b.name, "input": short(b.input, chars),
                                "t": round(time.monotonic() - t0, 1)}
                        rec["tool_calls"].append(call)
                        pending[b.id] = call
                    elif isinstance(b, TextBlock) and b.text.strip():
                        rec["texts"].append(short(b.text, chars))
            elif isinstance(msg, UserMessage) and isinstance(msg.content, list):
                for b in msg.content:
                    if isinstance(b, ToolResultBlock) and b.tool_use_id in pending:
                        pending[b.tool_use_id]["is_error"] = bool(b.is_error)
                        pending[b.tool_use_id]["result"] = short(result_text(b), chars)
            elif isinstance(msg, ResultMessage):
                rec["result"] = {
                    "subtype": msg.subtype, "is_error": msg.is_error, "num_turns": msg.num_turns,
                    "total_cost_usd": msg.total_cost_usd, "duration_ms": msg.duration_ms,
                    "usage": msg.usage, "final": short(msg.result or "", chars),
                    "permission_denials": getattr(msg, "permission_denials", None),
                }
    except Exception as e:  # SDK 出错时也要留下记录
        rec["exception"] = f"{type(e).__name__}: {e}"
    rec["seconds"] = round(time.monotonic() - t0, 1)
    out.mkdir(parents=True, exist_ok=True)
    (out / "record.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    return rec


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--task", required=True)
    p.add_argument("--model", default=os.environ.get("ANTHROPIC_MODEL_ID", "claude-haiku-5-5"))
    p.add_argument("--max-turns", type=int, default=20)
    p.add_argument("--budget", type=float, default=0.20)
    p.add_argument("--out", default="/out")
    p.add_argument("--record-chars", type=int, default=600, help="每条记录最多留多少字符（泄漏检查要看全文，CI 里调大）")
    a = p.parse_args()
    rec = asyncio.run(run(a.task, a.model, a.max_turns, a.budget, Path(a.out), a.record_chars))
    r = rec.get("result", {})
    print(json.dumps({"tool_calls": len(rec["tool_calls"]), "subtype": r.get("subtype"),
                      "cost": r.get("total_cost_usd"), "seconds": rec["seconds"],
                      "exception": rec.get("exception")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
