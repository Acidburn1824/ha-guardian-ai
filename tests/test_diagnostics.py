import importlib.util
from pathlib import Path
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import unittest
spec=importlib.util.spec_from_file_location("diagnostics",Path(__file__).resolve().parents[1]/"custom_components/guardian_ai/diagnostics.py")
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class DiagnosticsTests(unittest.TestCase):
    def test_idle_opt_in(self):
        now=datetime.now(timezone.utc)
        s=SimpleNamespace(entity_id="automation.a",state="on",attributes={"last_triggered":now-timedelta(hours=200)})
        self.assertEqual(len(m.inspect_extra([s],set(),{"automation.a"},now,168)),1)
        self.assertEqual(m.inspect_extra([s],set(),set(),now,168),[])
    def test_privacy_and_dedupe(self):
        a={"entity":"sensor.private","type":"low_battery","severity":"warning","value":2}
        self.assertEqual(m.anonymize([a]),[{"type":"low_battery","severity":"warning"}])
        self.assertEqual(m.new_warnings([a],[a]),[])
        self.assertEqual(m.new_warnings([],[a]),[a])
