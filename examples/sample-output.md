# 📚 arXiv Daily Digest — 2026-02-28

📄 **G-LoG Bi-filtration for Medical Image Classification**
👤 Qingsong Wang, Jiaxing He, Bingzhe Hou 等 | 🔗 https://arxiv.org/abs/2602.18329
🏷️ TDA, 多参数持久同调, 医学影像

TL;DR：用高斯-拉普拉斯算子构造双参数过滤，提取更丰富的拓扑特征做医学图像分类
动机：单参数持久同调丢失了太多几何信息，需要多角度观察
方法：LoG 增强边界 → 双参数过滤 → 持久同调 → MLP 分类
结果：简单 MLP + 拓扑特征 ≈ ResNet/AutoML 水平
意义：证明拓扑特征蕴含很强的结构信息，小模型也能打
代码：📭 暂无开源代码

---

📄 **Topological Shape Transform for Thymus Structures**
👤 Haochen Yang, Vadim Lebovici, Andreas Tarcevski 等 | 🔗 https://arxiv.org/abs/2602.18889
🏷️ TDA, 欧拉特征变换, 计算生物学

TL;DR：提出 SampEuler 方法，通过采样策略增强欧拉特征变换的鲁棒性
动机：ECT 对噪声太敏感，在真实生物数据上不稳定
方法：对 ECT 引入采样策略 + 稳定性理论证明
结果：在检测胸腺衰老形态差异时超越持久同调和深度学习
意义：TDA 在小样本+形状敏感任务有独特优势
代码：💻 https://github.com/xxx/sampeuler ⭐42 | 最后更新 2026-02-15
