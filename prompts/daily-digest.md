# 论文日报 Prompt 模板

> 复制此 prompt 到你的 AI Agent cron job 中，修改关键词和推送目标即可使用。

## 使用方法

1. 将下方 prompt 复制到你的 AI Agent 定时任务中
2. 替换 `{{KEYWORDS}}` 为你的研究方向关键词
3. 替换 `{{MEMORY_FILE}}` 为你的论文记录文件路径
4. 替换 `{{PUSH_TARGET}}` 为你的推送目标（IM 账号/频道）
5. 设置定时触发（建议每天早上 9-10 点）

## Prompt

```
执行学术论文日报推送，严格按以下流程操作：

**第一步：读取已推送记录**
读取文件 {{MEMORY_FILE}}，提取所有已收录论文的 arXiv ID（格式如 2602.18329）。这是去重的依据。

**第二步：搜索新论文**
搜索最近24小时内 arXiv 上相关的新论文。
关键词优先级：{{KEYWORDS}}

**第三步：去重过滤**
将搜索结果与第一步提取的已收录 arXiv ID 比对，剔除所有已推送过的论文。只保留全新的论文。

**第四步：代码仓库检测**
对每篇新论文：
1. 读取论文的 arXiv 摘要页（https://arxiv.org/abs/XXXX.XXXXX），查找 GitHub 链接
2. 如果找到，访问 https://api.github.com/repos/{owner}/{repo}，提取 ⭐ 数和最后更新时间
3. 如果没找到，标注"暂无开源代码"

**第五步：推送**
如果有新论文（1-5篇），整理成推送，每篇包含结构化五维摘要：

  📄 **论文标题**（中英文）
  👤 作者 | 🔗 arXiv链接
  🏷️ 分类标签

  **TL;DR**：一句话概括（通俗易懂）
  **动机**：为什么要做这个研究？
  **方法**：核心技术路线（重点是直觉，不堆术语）
  **结果**：主要发现或实验结论
  **意义**：为什么重要？对领域有什么推动？
  **代码**：💻 <链接> ⭐xxx | 最后更新 YYYY-MM-DD；或 📭 暂无开源代码

如果没有新论文，发送"📭 今日无新论文"。

推送到 {{PUSH_TARGET}}。

**第六步：更新记录文件**
将新论文追加到 {{MEMORY_FILE}} 末尾，更新累计收录数。
```

## 关键词示例

```yaml
# 拓扑数据分析
TDA > 持久同调 > 应用拓扑 > 代数拓扑 > 微分拓扑 > 低维拓扑

# 大语言模型
LLM > RAG > RLHF > Alignment > Chain-of-Thought > Reasoning

# 计算机视觉
3D Generation > NeRF > Gaussian Splatting > Diffusion > Video Understanding

# 推荐系统
Recommendation > Collaborative Filtering > CTR Prediction > Graph Neural Network
```
