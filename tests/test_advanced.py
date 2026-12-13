import importlib.util
from pathlib import Path
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import unittest
spec=importlib.util.spec_from_file_location("advanced",Path(__file__).resolve().parents[1]/"custom_components/guardian_ai/advanced.py")
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class AdvancedTests(unittest.TestCase):
    def test_silence(self):
        now=datetime.now(timezone.utc)
        s=SimpleNamespace(entity_id="sensor.a",state="20",last_reported=now-timedelta(hours=25))
        self.assertEqual(len(m.inspect_silent([s],{"sensor.a"},set(),now,24)),1)
        self.assertEqual(m.inspect_silent([s],set(),set(),now,24),[])
        self.assertEqual(m.inspect_silent([s],{"sensor.a"},{"sensor.a"},now,24),[])
        s.last_reported=now
        self.assertEqual(m.inspect_silent([s],{"sensor.a"},set(),now,24),[])
