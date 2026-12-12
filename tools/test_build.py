import json
import unittest
from unittest.mock import patch

if __package__:
    from . import build
else:
    import build


ROWS = [
    {"id": 1, "name": "solved-math-problems", "category": "math", "stars": 2},
    {"id": 2, "name": "nature-paper-polishing-codex-skill", "category": "skills", "stars": 32},
    {"id": 3, "name": "new-project", "category": "math", "stars": 0},
    {"id": 4, "name": "fork-example", "category": "forks", "stars": 3},
]
for row in ROWS:
    row.update(pushed=f"2026-11-0{row['id']}T00:00:00Z", language="", description="示例")


class BuildTests(unittest.TestCase):
    def test_summary_links_and_most_recent(self):
        text = build.readme(ROWS)
        self.assertIn("4 个公开仓库 · 共 37 个星标", text)
        self.assertIn("★ 32", text)
        self.assertIn(f"[数学 2]({build.SITE}#math)", text)
        for key in build.CATEGORIES:
            self.assertIn(f"]({build.SITE}#{key})", text)
        latest = next(line for line in text.splitlines() if line.startswith("**最近更新**"))
        self.assertNotIn("solved-math-problems", latest)
        self.assertLess(latest.index("fork-example"), latest.index("new-project"))
        self.assertLess(latest.index("new-project"), latest.index("nature-paper"))

    def test_missing_projects_and_grouping(self):
        text = build.readme(ROWS)
        self.assertIn("<details open>", text)
        self.assertNotIn("ordered-partition", text)
        groups = text[text.index("<details open>"):]
        for row in ROWS:
            self.assertEqual(groups.count(f"/{row['name']})"), 1)
        self.assertIn("其他仓库（2）", groups)
        self.assertNotIn("其他仓库", build.readme(ROWS[:2]))
        self.assertNotIn("solved-math-problems", build.readme(ROWS[1:]))

    def test_svg_and_site_use_the_same_points(self):
        points = [dict(row, x=0.1, y=0.2, z=0.3) for row in ROWS]
        with patch.object(build.galaxy, "layout", return_value=points), \
                patch.object(build.galaxy, "svg", return_value="<svg/>") as svg:
            files = build.generate(ROWS)
        svg.assert_called_once_with(points)
        self.assertEqual(files["assets/galaxy.svg"], "<svg/>\n")
        self.assertIn('src="assets/galaxy.svg"', files["README.md"])
        self.assertEqual(json.loads(files["site/repos.json"]), {
            "owner": build.OWNER, "categories": build.CATEGORIES, "repos": points,
        })


if __name__ == "__main__":
    unittest.main()
