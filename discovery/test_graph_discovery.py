import unittest
from graph_discovery import discover, graph_url, safe_link, Graph

class FakeGraph:
    def collection(self, path):
        data = {
            "me/joinedTeams": [{"id":"t","displayName":"Sample team"}],
            "teams/t/channels": [{"displayName":"General","webUrl":"https://teams.microsoft.com/l/channel/example"}, {"displayName":"Bad","webUrl":"https://teams.microsoft.com.evil.example/"}],
            "sites?search=Sample": [{"id":"s","displayName":"Sample site","webUrl":"https://example.sharepoint.com/sites/Sample"}],
            "sites/s/drives": [{"id":"d","name":"Documents","webUrl":"https://example.sharepoint.com/sites/Sample/Documents"}],
            "drives/d/root/children": [{"id":"f","name":"Guides","folder":{},"webUrl":"https://example.sharepoint.com/sites/Sample/Documents/Guides"}],
            "drives/d/items/f/children": [{"id":"i","name":"Guide.pdf","webUrl":"https://example.sharepoint.com/sites/Sample/Documents/Guides/Guide.pdf"}]
        }
        yield from data[path]

class Tests(unittest.TestCase):
    def test_discovery(self):
        rows, warnings = discover(FakeGraph(), "Sample")
        self.assertEqual(len(rows), 5)
        self.assertFalse(warnings)
        self.assertEqual(rows[-1]["kind"], "File")
        self.assertIn("Guides / Guide.pdf", rows[-1]["path"])
    def test_teams_only(self):
        rows, _ = discover(FakeGraph(), "")
        self.assertEqual(len(rows), 1)
    def test_bound(self):
        rows, warnings = discover(FakeGraph(), "Sample", limit=2)
        self.assertEqual(len(rows), 2)
        self.assertTrue(warnings)
    def test_urls(self):
        self.assertFalse(safe_link("https://example.sharepoint.com.evil.example/x", "SharePoint"))
        self.assertFalse(safe_link("https://user@teams.microsoft.com/x", "Teams"))
        self.assertFalse(safe_link("javascript:alert(1)", "Teams"))
        with self.assertRaises(ValueError):
            graph_url("https://evil.example/v1.0/me")
    def test_pagination(self):
        graph = Graph("fake")
        graph.get = lambda url: {"value":[1], "@odata.nextLink":"https://graph.microsoft.com/v1.0/page2"} if url.endswith("page1") else {"value":[2]}
        self.assertEqual(list(graph.collection("page1")), [1,2])
    def test_partial_failure(self):
        class Failing(FakeGraph):
            def collection(self,path):
                if path.startswith("sites?"):
                    raise RuntimeError("Graph HTTP 403")
                yield from super().collection(path)
        rows, warnings = discover(Failing(), "Sample")
        self.assertEqual(len(rows), 1)
        self.assertTrue(warnings)

if __name__ == "__main__":
    unittest.main()
