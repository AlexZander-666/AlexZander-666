import unittest
from xml.etree import ElementTree

if __package__:
    from . import galaxy
else:
    import galaxy


class GalaxyTests(unittest.TestCase):
    def test_new_projects_and_star_counts_do_not_rearrange_existing_orbits(self):
        rows = [{"id": i, "stars": 0} for i in range(1, 91)]
        points = galaxy.layout(rows)
        updated = galaxy.layout([dict(id=91, stars=10)] + list(reversed(rows)))
        self.assertEqual(points, updated[:0:-1])
        for point in points:
            x, y = galaxy.project(point)
            self.assertTrue(0 < x < galaxy.WIDTH)
            self.assertTrue(0 < y < galaxy.HEIGHT)
        rows[5]["stars"] = 50
        for a, b in zip(points, galaxy.layout(rows)):
            self.assertEqual(galaxy.project(a), galaxy.project(b))

    def test_one_vector_star_per_repo_and_no_embedded_images(self):
        rows = galaxy.layout([{"id": i, "stars": i} for i in range(1, 12)])
        svg = galaxy.svg(rows)
        self.assertEqual(svg, galaxy.svg(rows))
        root = ElementTree.fromstring(svg)
        self.assertNotIn("<image", svg)
        self.assertNotIn("<script", svg)
        self.assertNotIn("data:", svg)
        self.assertEqual(len(root.findall(".//*[@class='pulse']")), 3)
        # The central beacon uses the same shimmer as the project stars.
        self.assertEqual(len(root.findall(".//*[@class='star']")), len(rows) + 1)
