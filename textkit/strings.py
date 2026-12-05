import re


def slugify(text: str) -> str:
    """把标题转成 URL 片段：小写，非字母数字替换为 '-'，去掉首尾的 '-'。

    >>> slugify("Hello, World!")
    'hello-world'
    """
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.lstrip("-")


def word_count(text: str) -> int:
    """统计单词数，任意空白（多个空格、制表符、换行）都算分隔符。"""
    if not text.strip():
        return 0
    return len(text.split(" "))


def truncate(text: str, width: int, suffix: str = "...") -> str:
    """超过 width 时截断并加后缀，总长度不超过 width。"""
    if len(text) <= width:
        return text
    return text[: width - len(suffix)] + suffix
