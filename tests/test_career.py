import unittest
from career import render, fit, safe_link

class CareerTests(unittest.TestCase):
    def test_match_is_literal(self):
        self.assertEqual(fit({"title":"VMware Platform Engineer","description":"Python"},["VMware","Python","AWS"]),["VMware","Python"])
    def test_unsafe_link_and_escape(self):
        self.assertEqual(safe_link("javascript:alert(1)"),"")
        page=render({"jobs":[{"title":"<img onerror=alert(1)>","url":"javascript:alert(1)","company":"Lab"}]})
        self.assertIn("&lt;img",page)
        self.assertNotIn('href="javascript:',page)
    def test_dedupe(self):
        j={"title":"Platform","company":"Lab"}
        page=render({"jobs":[j,j]})
        self.assertEqual(page.count("<td>Lab</td>"),1)
    def test_empty_sources(self):
        self.assertIn("No matching records",render({}))
    def test_no_mutation(self):
        import copy
        data={"jobs":[{"title":"Lab"}],"skills":["Lab"]}
        snapshot=copy.deepcopy(data)
        render(data)
        self.assertEqual(data,snapshot)
