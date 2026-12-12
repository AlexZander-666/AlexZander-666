"""Regenerate the GitHub profile and its interactive repository catalog."""

from collections import Counter
import json
from pathlib import Path

if __package__:
    from . import catalog, galaxy, selections
else:
    import catalog
    import galaxy
    import selections


ROOT = Path(__file__).resolve().parents[1]
OWNER = catalog.OWNER
SITE = f"https://{OWNER.lower()}.github.io/{OWNER}/"
CATEGORIES = {
    "math": "数学", "skills": "智能体技能", "ml": "机器学习",
    "apps": "AI 应用", "tools": "工具与课程", "forks": "Forks",
}


def repo_link(name):
    return f"[{name}](https://github.com/{OWNER}/{name})"


def other_projects(rows):
    curated = {
        name
        for groups in selections.SECTIONS.values()
        for entries in groups.values()
        for names, _ in entries
        for name in names.split()
    }
    extra = [row for row in rows if row["name"] not in curated]
    if not extra:
        return ""
    groups = []
    for key, label in CATEGORIES.items():
        links = [repo_link(row["name"]) for row in extra if row["category"] == key]
        if links:
            groups.append(f"**{label}**\n\n" + " · ".join(links))
    summary = f"<summary><b>其他仓库（{len(extra)}）</b></summary>"
    return f"<details>\n{summary}\n\n" + "\n\n".join(groups) + "\n\n</details>"


def readme(rows):
    counts = Counter(row["category"] for row in rows)
    stars = sum(row["stars"] for row in rows)
    categories = " · ".join(
        f"[{label} {counts[key]}]({SITE}#{key})" for key, label in CATEGORIES.items()
    )
    latest = sorted(rows, key=lambda row: (row["pushed"], row["id"]), reverse=True)[:3]
    recent = " · ".join(repo_link(row["name"]) for row in latest)
    intro = f"""<a href="{SITE}"><img src="assets/galaxy.svg" alt="AlexZander 的仓库星系，点击进入交互星图" width="100%"></a>

<p align="center">
  <a href="{SITE}"><b>进入交互星图 ↗</b></a> · {len(rows)} 个公开仓库 · 共 {stars} 个星标<br>
  进入后可拖动旋转、滚轮或双指缩放。点中央亮星俯瞰旋臂，点周围的星查看项目。
</p>

我来自华东理工大学，研究**代数组合**和**有限域上的傅里叶分析**。我尤其关心排列与集合划分的计数多项式何时只有实根，以及当规模改变时，两组根是否交错。我用 **Lean 4** 将相关证明形式化，让计算机逐步核验推导。

在**机器学习**项目中，我用可穿戴设备的惯性信号检测跌倒，用 Wi-Fi 信号估计人体三维姿态。我也把文献检索、论文润色、代码协作和设备排障中的经验整理成可复用的 **Codex 技能与工作流**。

{categories}

**最近更新**　{recent}"""
    parts = [intro, selections.render(rows), other_projects(rows)]
    return "\n\n".join(filter(None, parts)) + "\n"


def generate(rows):
    points = galaxy.layout(rows)
    payload = {"owner": OWNER, "categories": CATEGORIES, "repos": points}
    return {
        "README.md": readme(rows),
        "assets/galaxy.svg": galaxy.svg(points).rstrip() + "\n",
        "site/repos.json": json.dumps(payload, ensure_ascii=False, allow_nan=False, indent=2) + "\n",
    }


def main():
    for filename, content in generate(catalog.fetch()).items():
        path = ROOT / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
