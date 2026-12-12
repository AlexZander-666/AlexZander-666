import io
import unittest
from unittest.mock import patch

if __package__:
    from . import catalog
else:
    import catalog


def repo(number, **changes):
    return {
        "id": number, "name": f"project-{number}", "owner": {"login": catalog.OWNER},
        "private": False, "visibility": "public", "fork": False,
        "language": None, "description": None, "stargazers_count": 0,
        "pushed_at": f"2026-11-{number:02}T00:00:00Z",
        **changes,
    }


class CatalogTests(unittest.TestCase):
    @patch.object(catalog, "PER_PAGE", 3)
    @patch.object(catalog, "_get")
    def test_public_pagination_dedup_and_order(self, get):
        get.side_effect = [
            {"public_repos": 4},
            [repo(1), repo(2), repo(3, name=catalog.OWNER)],
            [repo(2), repo(4, description="证明")],
        ]
        rows = catalog.fetch()
        self.assertIn("&page=2&", get.call_args.args[0])
        self.assertEqual([row["id"] for row in rows], [4, 2, 1])
        self.assertEqual(rows[0]["description"], "证明")

    @patch.object(catalog, "_get")
    def test_never_include_nonpublic_or_other_owners(self, get):
        get.side_effect = [
            {"public_repos": 1},
            [repo(1), repo(2, private=True), repo(3, visibility="internal"),
             repo(4, owner={"login": "someone-else"})],
        ]
        self.assertEqual([row["id"] for row in catalog.fetch()], [1])

    @patch.object(catalog, "_get")
    def test_reject_truncated_data(self, get):
        get.side_effect = [{"public_repos": 2}, [repo(1)]]
        with self.assertRaises(ValueError):
            catalog.fetch()

    @patch.object(catalog.time, "sleep")
    @patch.object(catalog, "urlopen")
    def test_retry_transient_failure(self, open_url, sleep):
        open_url.side_effect = [TimeoutError(), io.BytesIO(b"[]")]
        self.assertEqual(catalog._get("/repos"), [])
        sleep.assert_called_once()

    def test_categories(self):
        for category, fields in [
            ("forks", {"fork": True, "topics": ["codex-skill"]}),
            ("math", {"language": "Lean"}),
            ("math", {"name": "cyclotomic-tower-895449"}),
            ("ml", {"language": "TeX", "topics": ["deep-learning"]}),
            ("skills", {"topics": ["academic-writing"]}),
            ("apps", {"name": "new-ai-agent"}),
            ("tools", {}),
        ]:
            with self.subTest(fields=fields):
                self.assertEqual(catalog.category(repo(1, **fields)), category)


if __name__ == "__main__":
    unittest.main()
