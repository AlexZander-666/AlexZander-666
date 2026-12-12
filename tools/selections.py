"""Curated profile notes. A shared description can cover several repositories."""

if __package__:
    from .catalog import OWNER
else:
    from catalog import OWNER


SECTIONS = {
    "组合数学 · Lean 4 形式化": {
        "": [
            ("solved-math-problems", "研究总索引，汇集论文 PDF、版本 DOI、精确计算证书和 Lean 4 证明"),
        ],
        "排列统计": [
            ("cycle-minimum-descent-real-roots", "限定最小循环长度后，排列的下降数多项式只有实根"),
            ("long-cycle-excedance-interlacing", "长循环排列的超越数多项式相邻行交错"),
            ("excedance-cycle-profile-mixtures", "实根多项式的凸组合出现非实根，以及交错失效的例子"),
            ("unrestricted-tail-excedance-counterexample", "允许全部长循环时的非实根反例"),
        ],
        "有序集合划分": [
            ("ordered-partition-threshold-two ordered-partition-threshold-three "
             "ordered-partition-threshold-four", "固定阈值下最大的统一交错窗口"),
            ("ordered-partition-large-blocks", "大块的交错与阶乘矩"),
            ("ordered-partition-extreme-roots ordered-partition-inner-radii", "最外侧零点与最近的复零点"),
        ],
        "多面体与图多项式": [
            ("polygon-ehrhart-signs", "多边形面格的序多胞体中，各阶 Ehrhart 系数的符号"),
            ("equal-flags-order-polytopes", "旗向量相同，序多胞体的面数却不同"),
            ("clique-union-mobius-log-concavity", "完全图不交并的 Möbius 与 h-多项式之差具有对数凹性"),
        ],
        "Hurwitz 多项式": [
            ("half-genus-hurwitz-interlacing", "半亏格单调 Hurwitz 多项式的实根与交错"),
            ("hurwitz-two-profile-interlacing", "两个亏格二形变 Hurwitz 多项式严格交错"),
        ],
    },
    "机器学习研究代码": {
        "": [
            ("PhyCL_Net phycl-net-fall-detection phycl-net-data-availability PhyCL-FallDetect",
             "用可穿戴设备的惯性信号做轻量级跌倒检测"),
            ("mmfi-lightweight-wifi-pose", "面向部署的 WiFi-CSI 轻量级三维姿态估计"),
            ("hetero-gnn-acopf", "用带物理约束的异构图神经网络求解交流最优潮流"),
            ("orthogonal-learning-food-classification", "轻量网络中蒸馏与注意力的互补偏置"),
        ],
    },
    "智能体技能 · 学术写作": {
        "": [
            ("nature-paper-polishing-codex-skill", "按 Nature 标准润色学术稿件"),
            ("codex-paper-production-skills", "期刊论文写作流程"),
            ("chatgpt_pro_research", "把 ChatGPT Pro 的深度研究结果交给 Codex 执行"),
            ("cnki-skills", "知网文献检索、筛选与期刊查询"),
            ("ecust-course-paper-skills ecust-natural-science-latex-template", "华东理工课程论文与学报 LaTeX 模板"),
        ],
    },
    "智能体技能 · 开发工作流": {
        "": [
            ("codex-chatgpt-collaboration-skill", "让 Codex 请教 ChatGPT Pro，再在本地核验证据"),
            ("everything-codex awesome-codex-agents", "Codex CLI 配置和智能体合集"),
            ("codex-supervisor", "管理 Codex CLI 任务队列，自动从故障中恢复"),
            ("codex-frontend-precision codex-weapp-devtools-sidecar-skill", "前端还原与微信小程序调试"),
            ("codex-skills-direct-mirror claude-code-codex-skills xh-202616-expert-review", ""),
        ],
    },
    "智能体技能 · 设备与系统排障": {
        "CareSense 硬件": [
            ("esp32-caresense-provisioning-skill esp32-caresense-fix-and-flash-skill orangepi-live-repair-skills", ""),
        ],
        "OpenClaw 运维": [
            ("openclaw-orange-pi-uart-skill openclaw-runtime-ops-skills openclaw-runtime-surface-recovery "
             "openclaw-weixin-active-send-skill qq-onebot-openclaw-recovery", ""),
        ],
        "Windows 与数据": [
            ("windows-wechat-media-repair read-only-media-recovery clash-verge-dev-stability", ""),
        ],
    },
    "大模型应用与智能体": {
        "": [
            ("deepresearch-agent manus", "支持工具调用和沙箱执行的研究智能体平台"),
            ("Agentic-GraphRAG-Tutoring SparkCircuit", "用知识图谱做结构化抽取与教学辅导"),
            ("cross-border-compliance-agent", "附引用依据的跨境电商合规审计"),
            ("multi-model-health-agent", "多个服务协同分析体检报告"),
            ("AI-Hybrid-Development-Pipeline dify-platform TestMind alph-main-project-archive", ""),
        ],
    },
    "小工具与课程作业": {
        "": [
            ("Immortal", "「不灭的软件」，Windows 原生中文应用守护器"),
            ("Whisper", "Windows 离线按键语音输入"),
            ("sorting-animation-engine", "排序算法动画与性能对比"),
            ("AlexCode KesPlus-AuthFlow GeneMindTest", ""),
            ("university-physics-experiment", "大学物理偏振实验的数据分析与报告"),
        ],
    },
}

SHORT_LABELS = {
    "ordered-partition-threshold-three": "three",
    "ordered-partition-threshold-four": "four",
    "ordered-partition-inner-radii": "inner-radii",
}
SHOW_STARS = {"nature-paper-polishing-codex-skill", "codex-chatgpt-collaboration-skill"}


def render(rows) -> str:
    stars = {row["name"]: row["stars"] for row in rows}
    sections = []
    for index, (title, groups) in enumerate(SECTIONS.items()):
        blocks = []
        for heading, entries in groups.items():
            items = []
            for names, note in entries:
                links = []
                for name in names.split():
                    if name not in stars:
                        continue
                    label = SHORT_LABELS.get(name, name) if links else name
                    link = f"[{label}](https://github.com/{OWNER}/{name})"
                    if name in SHOW_STARS:
                        link += f" ★ {stars[name]}"
                    links.append(link)
                if links:
                    items.append("- " + " · ".join(links) + (f" — {note}" if note else ""))
            if items:
                if heading:
                    blocks.append(f"**{heading}**")
                blocks.append("\n".join(items))
        if blocks:
            opening = "<details open>" if index == 0 else "<details>"
            summary = f"<summary><b>{title}</b></summary>"
            sections.append(f"{opening}\n{summary}\n\n" + "\n\n".join(blocks) + "\n\n</details>")
    return "\n\n".join(sections)
