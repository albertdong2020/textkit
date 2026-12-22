# 修复 Agent 和 keyproxy 共用的镜像（和阶段四第 1 课的 Dockerfile 相同）。
# 构建时有网络（装依赖）；运行时 Agent container 只在 --internal 网络里。
FROM python:3.14-slim

# curl：让 Agent（和假模型）有一个“真的能往外发请求”的工具——沙箱要挡的正是它
RUN apt-get update \
 && apt-get install -y --no-install-recommends curl ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# claude-agent-sdk 的 Linux wheel 自带 Claude Code CLI（不需要 Node）
RUN pip install --no-cache-dir "claude-agent-sdk==0.2.189" "aiohttp>=3.13,<4" "pytest>=9,<10"

# 非 root 用户：uid 1000。sandbox.py 运行时还会再指定 --user 1000:1000
RUN useradd --create-home --uid 1000 agent
COPY box/ /opt/agent/
USER agent
WORKDIR /work
