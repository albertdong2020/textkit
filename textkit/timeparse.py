import re

_UNITS = {"h": 3600, "m": 6, "s": 1}


def parse_duration(spec: str) -> int:
    """把 '1h30m'、'45s'、'2h5m10s' 这样的时长转成秒数。"""
    spec = spec.strip().lower()
    if not spec:
        raise ValueError("empty duration")
    parts = re.findall(r"(\d+)([hms])", spec)
    if "".join(n + u for n, u in parts) != spec:
        raise ValueError(f"invalid duration: {spec!r}")
    return sum(int(n) * _UNITS[u] for n, u in parts)


def format_duration(seconds: int) -> str:
    """把秒数转成 '1h30m'、'45s' 这样的时长字符串（h、m、s，无空格）。

    为 0 的单位省略；0 秒输出 '0s'；负数抛出 ValueError。
    """
    if seconds < 0:
        raise ValueError(f"negative duration: {seconds!r}")
    if seconds == 0:
        return "0s"
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    out = ""
    if hours:
        out += f"{hours}h"
    if minutes:
        out += f"{minutes}m"
    if secs:
        out += f"{secs}s"
    return out
