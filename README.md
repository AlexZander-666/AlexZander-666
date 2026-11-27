<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/px-header-dark.svg">
  <img alt="Bowen Zuo — Algebraic combinatorics, verified in Lean 4, and agents that help." src="assets/px-header-light.svg" width="100%">
</picture>

<br>

我来自华东理工大学，主要做两件事：一是研究代数组合里多项式的实根与交错性质，并用 Lean 4 形式化验证证明；二是给 AI 智能体写技能和工作流，让它们能可靠地完成科研写作、开发和设备排障。

下面的仓库按主题分好了类，点卡片可以看到该类的全部仓库。

<p align="center">
  <a href="https://github.com/search?q=user%3AAlexZander-666+topic%3Aalgebraic-combinatorics&type=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/px-card-math-dark.svg"><img alt="Mathematics" src="assets/px-card-math-light.svg" width="49%"></picture></a>
  <a href="https://github.com/search?q=user%3AAlexZander-666+topic%3Acodex-skill&type=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/px-card-skills-dark.svg"><img alt="Agent Skills" src="assets/px-card-skills-light.svg" width="49%"></picture></a>
  <a href="https://github.com/search?q=user%3AAlexZander-666+topic%3Adeep-learning&type=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/px-card-ml-dark.svg"><img alt="Machine Learning" src="assets/px-card-ml-light.svg" width="49%"></picture></a>
  <a href="https://github.com/search?q=user%3AAlexZander-666+topic%3Allm-application&type=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/px-card-apps-dark.svg"><img alt="AI Applications" src="assets/px-card-apps-light.svg" width="49%"></picture></a>
  <a href="https://github.com/search?q=user%3AAlexZander-666+topic%3Atools&type=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/px-card-tools-dark.svg"><img alt="Tools and Coursework" src="assets/px-card-tools-light.svg" width="49%"></picture></a>
  <a href="https://github.com/AlexZander-666?tab=repositories&type=fork"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/px-card-forks-dark.svg"><img alt="Forks" src="assets/px-card-forks-light.svg" width="49%"></picture></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/px-divider-research-dark.svg">
  <img alt="Research" src="assets/px-divider-research-light.svg" width="100%">
</picture>

### 组合数学 · Lean 4 形式化

每个项目都包含论文、精确计算证书和 Lean 4 证明。全部结果、版本 DOI 和论文 PDF 见总索引 **[solved-math-problems](https://github.com/AlexZander-666/solved-math-problems)**。

**排列统计**
- [cycle-minimum-descent-real-roots](https://github.com/AlexZander-666/cycle-minimum-descent-real-roots) — 限定最小循环长度的排列，其下降数多项式只有实根
- [long-cycle-excedance-interlacing](https://github.com/AlexZander-666/long-cycle-excedance-interlacing) — 长循环排列的超越数多项式相邻行交错
- [excedance-cycle-profile-mixtures](https://github.com/AlexZander-666/excedance-cycle-profile-mixtures) — 实根多项式的凸组合出现非实根，以及交错失效的例子
- [unrestricted-tail-excedance-counterexample](https://github.com/AlexZander-666/unrestricted-tail-excedance-counterexample) — 允许全部长循环时的非实根反例

**有序集合划分**
- [ordered-partition-threshold-two](https://github.com/AlexZander-666/ordered-partition-threshold-two) · [three](https://github.com/AlexZander-666/ordered-partition-threshold-three) · [four](https://github.com/AlexZander-666/ordered-partition-threshold-four) — 固定阈值下最大的统一交错窗口
- [ordered-partition-large-blocks](https://github.com/AlexZander-666/ordered-partition-large-blocks) — 大块的交错与阶乘矩
- [ordered-partition-extreme-roots](https://github.com/AlexZander-666/ordered-partition-extreme-roots) · [inner-radii](https://github.com/AlexZander-666/ordered-partition-inner-radii) — 最外侧零点与最近的复零点

**多面体与图多项式**
- [polygon-ehrhart-signs](https://github.com/AlexZander-666/polygon-ehrhart-signs) — 多边形面格的序多胞体，其全部 Ehrhart 系数的符号
- [equal-flags-order-polytopes](https://github.com/AlexZander-666/equal-flags-order-polytopes) — 旗向量相同，但序多胞体的面数不同
- [clique-union-mobius-log-concavity](https://github.com/AlexZander-666/clique-union-mobius-log-concavity) — 完全图不交并的 Möbius 与 h-多项式之差是对数凹的

**Hurwitz 多项式**
- [half-genus-hurwitz-interlacing](https://github.com/AlexZander-666/half-genus-hurwitz-interlacing) — 半亏格单调 Hurwitz 多项式的实根与交错
- [hurwitz-two-profile-interlacing](https://github.com/AlexZander-666/hurwitz-two-profile-interlacing) — 两个亏格二形变 Hurwitz 多项式严格交错

### 机器学习研究代码

- [PhyCL_Net](https://github.com/AlexZander-666/PhyCL_Net) · [phycl-net-fall-detection](https://github.com/AlexZander-666/phycl-net-fall-detection) · [phycl-net-data-availability](https://github.com/AlexZander-666/phycl-net-data-availability) · [PhyCL-FallDetect](https://github.com/AlexZander-666/PhyCL-FallDetect) — 可穿戴惯性信号的轻量跌倒检测
- [mmfi-lightweight-wifi-pose](https://github.com/AlexZander-666/mmfi-lightweight-wifi-pose) — 部署约束下基于 WiFi-CSI 的轻量 3D 姿态估计
- [hetero-gnn-acopf](https://github.com/AlexZander-666/hetero-gnn-acopf) — 用物理约束的异构图神经网络求解交流最优潮流
- [orthogonal-learning-food-classification](https://github.com/AlexZander-666/orthogonal-learning-food-classification) — 轻量网络中蒸馏与注意力的互补偏置

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/px-divider-build-dark.svg">
  <img alt="Building with agents" src="assets/px-divider-build-light.svg" width="100%">
</picture>

### 智能体技能 · 学术写作

- [nature-paper-polishing-codex-skill](https://github.com/AlexZander-666/nature-paper-polishing-codex-skill) ★ 50 — 按 Nature 标准润色学术稿件
- [codex-paper-production-skills](https://github.com/AlexZander-666/codex-paper-production-skills) — 期刊论文生产流程
- [chatgpt_pro_research](https://github.com/AlexZander-666/chatgpt_pro_research) — 把 ChatGPT Pro 的深度研究结果交接给 Codex 执行
- [cnki-skills](https://github.com/AlexZander-666/cnki-skills) — 中国知网检索、筛选与期刊查询
- [ecust-course-paper-skills](https://github.com/AlexZander-666/ecust-course-paper-skills) · [ecust-natural-science-latex-template](https://github.com/AlexZander-666/ecust-natural-science-latex-template) — 华东理工课程论文与学报 LaTeX 模板

### 智能体技能 · 开发工作流

- [codex-chatgpt-collaboration-skill](https://github.com/AlexZander-666/codex-chatgpt-collaboration-skill) ★ 12 — Codex 自动请教 ChatGPT Pro，并在本地核验证据
- [everything-codex](https://github.com/AlexZander-666/everything-codex) · [awesome-codex-agents](https://github.com/AlexZander-666/awesome-codex-agents) — Codex CLI 的配置合集与代理集合
- [codex-supervisor](https://github.com/AlexZander-666/codex-supervisor) — Codex CLI 的任务队列与故障恢复守护进程
- [codex-frontend-precision](https://github.com/AlexZander-666/codex-frontend-precision) · [codex-weapp-devtools-sidecar-skill](https://github.com/AlexZander-666/codex-weapp-devtools-sidecar-skill) — 前端还原与微信小程序调试
- [codex-skills-direct-mirror](https://github.com/AlexZander-666/codex-skills-direct-mirror) · [claude-code-codex-skills](https://github.com/AlexZander-666/claude-code-codex-skills) · [xh-202616-expert-review](https://github.com/AlexZander-666/xh-202616-expert-review)

### 智能体技能 · 设备与系统排障

- **CareSense 硬件：** [esp32-caresense-provisioning-skill](https://github.com/AlexZander-666/esp32-caresense-provisioning-skill) · [esp32-caresense-fix-and-flash-skill](https://github.com/AlexZander-666/esp32-caresense-fix-and-flash-skill) · [orangepi-live-repair-skills](https://github.com/AlexZander-666/orangepi-live-repair-skills)
- **OpenClaw 运维：** [openclaw-orange-pi-uart-skill](https://github.com/AlexZander-666/openclaw-orange-pi-uart-skill) · [openclaw-runtime-ops-skills](https://github.com/AlexZander-666/openclaw-runtime-ops-skills) · [openclaw-runtime-surface-recovery](https://github.com/AlexZander-666/openclaw-runtime-surface-recovery) · [openclaw-weixin-active-send-skill](https://github.com/AlexZander-666/openclaw-weixin-active-send-skill) · [qq-onebot-openclaw-recovery](https://github.com/AlexZander-666/qq-onebot-openclaw-recovery)
- **Windows 与数据：** [windows-wechat-media-repair](https://github.com/AlexZander-666/windows-wechat-media-repair) · [read-only-media-recovery](https://github.com/AlexZander-666/read-only-media-recovery) · [clash-verge-dev-stability](https://github.com/AlexZander-666/clash-verge-dev-stability)

### 大模型应用与智能体

- [deepresearch-agent](https://github.com/AlexZander-666/deepresearch-agent) · [manus](https://github.com/AlexZander-666/manus) — 带工具调用和沙箱执行的研究智能体平台
- [Agentic-GraphRAG-Tutoring](https://github.com/AlexZander-666/Agentic-GraphRAG-Tutoring) · [SparkCircuit](https://github.com/AlexZander-666/SparkCircuit) — 知识图谱驱动的结构化抽取与辅导系统
- [cross-border-compliance-agent](https://github.com/AlexZander-666/cross-border-compliance-agent) — 带引用依据的跨境电商合规审计
- [multi-model-health-agent](https://github.com/AlexZander-666/multi-model-health-agent) — 体检报告的多服务分析流水线
- [AI-Hybrid-Development-Pipeline](https://github.com/AlexZander-666/AI-Hybrid-Development-Pipeline) · [dify-platform](https://github.com/AlexZander-666/dify-platform) · [TestMind](https://github.com/AlexZander-666/TestMind) · [alph-main-project-archive](https://github.com/AlexZander-666/alph-main-project-archive)

<details>
<summary><b>小工具与课程作业</b></summary>

<br>

- [Immortal](https://github.com/AlexZander-666/Immortal) — 不灭的软件：Windows 原生中文应用守护器
- [Whisper](https://github.com/AlexZander-666/Whisper) — Windows 离线按键语音输入
- [sorting-animation-engine](https://github.com/AlexZander-666/sorting-animation-engine) — 排序算法动画与性能对比
- [AlexCode](https://github.com/AlexZander-666/AlexCode) · [KesPlus-AuthFlow](https://github.com/AlexZander-666/KesPlus-AuthFlow) · [GeneMindTest](https://github.com/AlexZander-666/GeneMindTest)
- [university-physics-experiment](https://github.com/AlexZander-666/university-physics-experiment) — 大学物理偏振实验的数据分析与报告

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/px-footer-dark.svg">
  <img alt="" src="assets/px-footer-light.svg" width="100%">
</picture>
