# textkit

一个小型文本与数据工具库。

## 快速上手

求平均值（`textkit.stats.mean`）：

```
>>> from textkit.stats import mean
>>> mean([1, 2, 3, 4])
2.5

```

去重并保持原有顺序（`textkit.collections_utils.dedupe`）：

```
>>> from textkit.collections_utils import dedupe
>>> dedupe([3, 1, 3, 2, 1])
[3, 1, 2]

```

超长截断并加后缀（`textkit.strings.truncate`）：

```
>>> from textkit.strings import truncate
>>> truncate("hello world", 8)
'hello...'

```

## 运行测试

```
python -m pytest -q
```

## 贡献流程

- 不直接向 `main` 推送。每个改动建一个分支，通过 Pull Request 合并。
- 分支名：`fix/<简述>`、`feat/<简述>`、`docs/<简述>`、`test/<简述>`、`chore/<简述>`。
- 提交信息：`<类型>(<范围>): <说明>`，例如 `docs(readme): 补充运行测试的命令`。
