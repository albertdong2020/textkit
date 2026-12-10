import re

_UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(spec: str) -> int:
    """把 '1h30m'、'45s'、'2h5m10s' 这样的时长转成秒数。"""
    spec = spec.strip().lower()
    if not spec:
        raise ValueError("empty duration")
    parts = re.findall(r"(\d+)([hms])", spec)
    if "".join(n + u for n, u in parts) != spec:
        raise ValueError(f"invalid duration: {spec!r}")
    return sum(int(n) * _UNITS[u] for n, u in parts)
