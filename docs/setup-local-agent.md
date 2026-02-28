# 本地 AI Agent 部署指南

> 适合已有 AI Agent 框架的用户，更灵活，支持任意 IM 推送。

## 适用框架

- OpenClaw
- Claude Code
- 任何支持定时任务 + LLM 调用的 Agent 框架

## 步骤

### 1. 创建论文记录文件

```bash
mkdir -p ~/papers
cat > ~/papers/arxiv-digest.md << 'INIT'
# 论文阅读库

> 来源：arXiv Daily Digest 每日推送

## 统计
- 累计收录：0 篇
- 起始日期：$(date +%Y-%m-%d)
---
INIT
```

### 2. 配置 Prompt

复制 `prompts/daily-digest.md` 中的 prompt 模板，替换三个变量：
- `{{KEYWORDS}}`：你的研究方向关键词
- `{{MEMORY_FILE}}`：上一步创建的文件绝对路径
- `{{PUSH_TARGET}}`：你的 IM 推送目标

### 3. 设置定时任务

以 OpenClaw 为例：

```bash
openclaw cron add \
  --name arxiv-digest \
  --cron "0 2 * * 1-5" \
  --tz Asia/Shanghai \
  --session isolated \
  --message "你的完整 prompt..." \
  --model deepseek/deepseek-chat \
  --timeout-seconds 300 \
  --deliver \
  --channel feishu
```

### 4. 测试

```bash
openclaw cron run arxiv-digest
```

## 成本估算

| 模型 | 每日成本（约5篇论文） |
|------|---------------------|
| DeepSeek Chat | ¥0.1-0.3 |
| Claude Haiku | ¥0.3-0.5 |
| GPT-4o-mini | ¥0.2-0.4 |
| Claude Opus | ¥3-5 |

推荐用便宜模型跑日报，深度分析时再用强模型。
