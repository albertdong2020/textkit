"""ci_check：PR 有没有弄坏原来能过的测试（ci.yml 用）。

textkit 的 main 故意留着 5 个 bug（6 个失败的测试），“全绿才算过”会让每个 PR 都红。
所以比较两边：head 失败的测试必须是 base 失败的测试的子集。

    python ci_check.py --base <main 的目录> --head <PR 的目录>
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


def clean_env() -> dict[str, str]:
    """跑仓库代码的子进程，环境变量里只有这几个。这只是少给一点，不是隔离：同一用户的进程仍能互相读。"""
    return {k: v for k, v in os.environ.items()
            if k.upper() in ("PATH", "HOME", "LANG", "SYSTEMROOT", "TEMP", "TMP", "LD_LIBRARY_PATH")}


def parse_junit(path: Path) -> dict[str, bool]:
    """junit xml → {测试 id: 过没过}。收集失败（import 报错等）也算一条失败。"""
    out: dict[str, bool] = {}
    for case in ET.parse(path).getroot().iter("testcase"):
        ok = case.find("failure") is None and case.find("error") is None
        out[f'{case.get("classname")}::{case.get("name")}'] = ok
    return out


def run_tests(repo: Path) -> dict[str, bool]:
    with tempfile.TemporaryDirectory() as tmp:
        xml = Path(tmp) / "junit.xml"
        r = subprocess.run([sys.executable, "-I", "-m", "pytest", "-q", "-p", "no:cacheprovider",
                            f"--junitxml={xml}", "tests"], cwd=repo, env=clean_env(), timeout=300)
        if r.returncode not in (0, 1) and not xml.exists():
            raise SystemExit(f"pytest 没跑起来（exit {r.returncode}）：{repo}")
        return parse_junit(xml)


def compare(base: dict[str, bool], head: dict[str, bool]) -> dict[str, list[str]]:
    return {
        "broken": sorted(t for t, ok in head.items() if not ok and base.get(t, True)),   # 新测试失败也算
        "missing": sorted(t for t, ok in base.items() if ok and t not in head),          # 原来能过的测试不见了
        "fixed": sorted(t for t, ok in head.items() if ok and base.get(t) is False),
        "still_failing": sorted(t for t, ok in head.items() if not ok and base.get(t) is False),
    }


def summary(d: dict[str, list[str]]) -> str:
    names = {"broken": "弄坏的", "missing": "消失的", "fixed": "修好的", "still_failing": "本来就失败的"}
    lines = ["| | 个数 | 测试 |", "| --- | --- | --- |"]
    lines += [f"| {names[k]} | {len(v)} | {'<br>'.join(v)} |" for k, v in d.items()]
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--base", type=Path, required=True)
    p.add_argument("--head", type=Path, required=True)
    a = p.parse_args()
    d = compare(run_tests(a.base), run_tests(a.head))
    text = summary(d)
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(text + "\n")
    return 1 if d["broken"] or d["missing"] else 0


if __name__ == "__main__":
    sys.exit(main())
