import importlib.util
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location("history", Path(__file__).resolve().parents[1]/"custom_components/guardian_ai/history.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class HistoryTests(unittest.TestCase):
    def test_lifecycle(self):
        item = {"entity":"light.a","type":"unavailable","severity":"warning"}
        a,c = m.reconcile([],[],[item],{"light.a"},set(),set(),"t1")
        a,c = m.reconcile(a,c,[item],{"light.a"},set(),set(),"t2")
        self.assertEqual(a[0]["first_detected"],"t1")
        a,c = m.reconcile(a,c,[],{"light.a"},set(),{"light.a"},"t3")
        self.assertEqual(len(a),1)
        a,c = m.reconcile(a,c,[],{"light.a"},set(),set(),"t4")
        self.assertEqual(a,[])
        self.assertEqual(c[0]["closed_at"],"t4")
        self.assertEqual(c[0]["closure_reason"],"no_longer_detected")
    def test_exclusion(self):
        item = {"entity":"light.a","type":"unavailable","severity":"warning","first_detected":"t1"}
        a,c = m.reconcile([item],[],[],{"light.a"},{"light.a"},set(),"t2")
        self.assertEqual(c[0]["closure_reason"],"excluded")
    def test_retention(self):
        a,c = m.reconcile([], [{"n":n} for n in range(220)], [],set(),set(),set(),"t1")
        self.assertEqual(len(c),200)
    def test_missing_observation_keeps_incident(self):
        item={"entity":"sensor.a","type":"low_battery","severity":"warning","first_detected":"t1"}
        a,c=m.reconcile([item],[],[],set(),set(),set(),"t2")
        self.assertEqual(a[0]["observation"],"not_observed")
        self.assertEqual(c,[])
    def test_pending_is_unverified(self):
        item={"entity":"sensor.a","type":"unavailable","severity":"warning","first_detected":"t1","observation":"not_observed"}
        a,c=m.reconcile([item],[],[],{"sensor.a"},set(),{"sensor.a"},"t2")
        self.assertEqual(a[0]["observation"],"pending")
        a,c=m.reconcile(a,c,[{"entity":"sensor.a","type":"unavailable","severity":"warning"}],{"sensor.a"},set(),set(),"t3")
        self.assertNotIn("observation",a[0])
        self.assertEqual(a[0]["first_detected"],"t1")
