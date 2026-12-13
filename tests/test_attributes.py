import importlib.util
import json
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location("attributes", Path(__file__).resolve().parents[1]/"custom_components/guardian_ai/attributes.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class AttributeTests(unittest.TestCase):
    def test_budget(self):
        rows = [{"entity": "sensor."+str(i), "recommendation":"é"*500} for i in range(100)]
        result = m.bounded_incidents(rows)
        self.assertTrue(result["truncated"])
        self.assertLessEqual(len(json.dumps(result["incidents"], ensure_ascii=True).encode()),10000)
    def test_empty_and_limit(self):
        self.assertFalse(m.bounded_incidents([])["truncated"])
        self.assertTrue(m.bounded_incidents([{}]*30,limit=20)["truncated"])
    def test_score(self):
        rows=[{"entity":"a","severity":"warning"},{"entity":"a","severity":"warning"},{"entity":"b","severity":"info"},{"entity":"outside","severity":"warning"}]
        self.assertEqual(m.health_score({"a","b","c","d"},rows,{"c"}),50)
        self.assertIsNone(m.health_score([],[],[]))
