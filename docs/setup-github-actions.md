# GitHub Actions 部署指南

> 零基础设施，Fork 即用。

## 前置条件

- 一个 GitHub 账号
- 一个 LLM API Key（推荐 DeepSeek，最便宜）
- （可选）IM 推送的 Webhook URL

## 步骤

### 1. Fork 本仓库

点击右上角 Fork 按钮。

### 2. 配置 Secrets

进入你 Fork 的仓库 → Settings → Secrets and variables → Actions → New repository secret：

| Secret 名称 | 说明 | 示例 |
|-------------|------|------|
| `LLM_API_KEY` | LLM API 密钥 | `sk-xxx` |
| `LLM_BASE_URL` | API 地址 | `https://api.deepseek.com/v1` |
| `WEBHOOK_URL` | （可选）IM 推送地址 | 飞书/钉钉/Slack Webhook |

### 3. 配置 Variables

Settings → Secrets and variables → Actions → Variables：

| Variable 名称 | 说明 | 示例 |
|---------------|------|------|
| `KEYWORDS` | 研究方向关键词，逗号分隔 | `TDA, persistent homology, applied topology` |
| `MODEL_NAME` | 模型名称 | `deepseek-chat` |
| `LANGUAGE` | 摘要语言 | `Chinese` |

### 4. 启用 Actions

进入 Actions 标签页 → 点击 "I understand my workflows, go ahead and enable them"。

### 5. 手动测试

Actions → `arXiv Daily Digest` → Run workflow → 等待约 5-10 分钟。

成功后会在仓库生成当天的论文摘要 Markdown 文件。

### 6. 自动运行

默认每天 UTC 2:00（北京时间 10:00）自动运行。可在 `.github/workflows/daily.yml` 中修改：

```yaml
on:
  schedule:
    - cron: '0 2 * * *'  # UTC 2:00 = 北京时间 10:00
```

## 推送配置

### 飞书

1. 在飞书群里添加自定义机器人，获取 Webhook URL
2. 将 URL 填入 `WEBHOOK_URL` Secret

### Telegram

1. 创建 Bot（@BotFather），获取 Token
2. 获取 Chat ID
3. `WEBHOOK_URL` 填 `https://api.telegram.org/bot<TOKEN>/sendMessage?chat_id=<CHAT_ID>`

### 不推送

不配置 `WEBHOOK_URL` 即可，论文摘要会直接 commit 到仓库的 `papers/` 目录。
