import json, unittest
from pathlib import Path
from lab import *
from demo import run
DATA=json.loads(Path("examples/fictional_input.json").read_text())
class TestLab(unittest.TestCase):
    def test_dashboard_escape(self):
        h=dashboard([{"title":"<script>","score":5,"next_action":"review"}],[],[])
        self.assertIn("&lt;script&gt;",h);self.assertNotIn("<script>",h)
    def test_demo(self):
        before=json.dumps(DATA,sort_keys=True)
        self.assertIsNotNone(run(DATA))
        self.assertEqual(json.dumps(DATA,sort_keys=True),before)
