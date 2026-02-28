# 📚 arXiv Daily Digest

> 让 AI 每天帮你读论文：自动抓取 arXiv 新论文 → 结构化五维摘要 → 推送到 IM → 写入本地知识库

## 这是什么？

一套基于 LLM 的学术论文日报系统。每天自动：

1. 🔍 按你的研究方向从 arXiv 抓取新论文
2. 🧠 用 AI 生成结构化五维摘要（TL;DR / 动机 / 方法 / 结果 / 意义）
3. 💻 自动检测论文是否有开源代码，查 GitHub ⭐ 数
4. 📮 推送到你的 IM（飞书 / Telegram / Discord 等）
5. 📝 写入本地知识库，自动去重，持续积累

## 效果展示

每天早上你会收到这样的推送：

```
📄 G-LoG Bi-filtration for Medical Image Classification
   G-LoG 双参数过滤：用拓扑特征做医学图像分类
👤 Qingsong Wang 等 | 🔗 arxiv.org/abs/2602.18329
🏷️ TDA / 多参数持久同调 / 医学影像

TL;DR：用高斯-拉普拉斯算子构造双参数过滤，提取更丰富的拓扑特征做医学图像分类
动机：单参数持久同调丢失了太多几何信息，需要多角度观察
方法：LoG 增强边界 → 双参数过滤 → 持久同调 → MLP 分类
结果：简单 MLP + 拓扑特征 ≈ ResNet/AutoML 水平
意义：证明拓扑特征蕴含很强的结构信息，小模型也能打
代码：💻 github.com/xxx/xxx ⭐128 | 最后更新 2026-02-20
```

## 架构

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  定时触发器   │────▶│  arXiv 抓取  │────▶│  去重过滤    │
│ (cron/GH     │     │  (API/爬虫)  │     │ (对比已收录)  │
│  Actions)    │     └─────────────┘     └──────┬──────┘
└─────────────┘                                 │
                                                ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  知识库归档   │◀────│  IM 推送     │◀────│  AI 摘要     │
│ (Markdown)   │     │ (飞书/TG/...)│     │ (五维结构化)  │
└─────────────┘     └─────────────┘     └──────┬──────┘
                                                │
                                         ┌──────┴──────┐
                                         │ GitHub 代码  │
                                         │  检测 (API)  │
                                         └─────────────┘
```

## 快速开始

提供两种部署方式，选适合你的：

### 方式一：GitHub Actions（零基础设施，推荐新手）

Fork 本仓库，配置几个 Secret 就能跑。详见 [GitHub Actions 部署指南](docs/setup-github-actions.md)。

### 方式二：本地 AI Agent（更灵活）

如果你已经在用 AI Agent 框架（OpenClaw / Claude Code 等），可以直接用 prompt 模板配置 cron job。详见 [本地部署指南](docs/setup-local-agent.md)。

## 核心设计

### 五维结构化摘要

不是让 AI "随便总结一下"，而是强制输出五个维度：

| 维度 | 作用 | 示例 |
|------|------|------|
| **TL;DR** | 一句话概括，快速判断相关性 | "用持久同调做蛋白质结构分类" |
| **动机** | 为什么做这个研究 | "现有方法忽略了拓扑结构信息" |
| **方法** | 核心技术路线 | "点云→Rips复形→持久图→SVM" |
| **结果** | 主要发现 | "在 X 数据集上 SOTA，提升 3.2%" |
| **意义** | 对领域的推动 | "首次将 TDA 引入该问题" |

灵感来自 [daily-arXiv-ai-enhanced](https://github.com/dw-dengwei/daily-arXiv-ai-enhanced)（⭐2.3k），在其基础上增加了数学直觉解释和代码检测。

### 代码仓库检测

自动从论文页面提取 GitHub 链接，调 API 查 ⭐ 数和最后更新时间。帮你快速判断这篇论文有没有可复现的代码。

### 去重与知识积累

每次推送前对比已收录的 arXiv ID，不会重复推送。所有论文自动归档到 Markdown 文件，形成可检索的个人论文库。

## 自定义

修改 `prompts/daily-digest.md` 中的关键词即可换研究方向：

```yaml
# 拓扑学
关键词：TDA > 持久同调 > 应用拓扑 > 代数拓扑

# NLP
关键词：LLM > RAG > Alignment > Reasoning

# CV
关键词：3D Generation > NeRF > Diffusion > Video Understanding
```

模型无关，可用 Claude / GPT / DeepSeek / Qwen。DeepSeek 最便宜（约 ¥0.2/天）。

## 致谢

- [daily-arXiv-ai-enhanced](https://github.com/dw-dengwei/daily-arXiv-ai-enhanced) — 结构化摘要灵感来源
- [arXiv API](https://arxiv.org/help/api) — 论文数据源

## License

MIT
